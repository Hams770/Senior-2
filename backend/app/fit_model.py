"""FR-09 fit classifier: DeBERTa-v3-small (final model), with BERT-Tiny + Knowledge as the fallback.

The model reads the CV text and the job text and gives probabilities for No Fit, Potential Fit and Good Fit. It is
evidence for HR only: it never changes the score and never rejects anyone. Because the model misses many Good Fit
pairs, a candidate whose P(Good Fit) reaches the model's review threshold is flagged for HR review instead of being
left to the predicted label. Every experiment behind the models: experiments/ (RESULTS.md).

Models are listed in models/fit_model.json in order of preference. The first one that loads is used:
  1. M7 DeBERTa-v3-small + Knowledge v1 + evidence selection (568 MB, not in git: python -m app.cli fetch-model)
  2. M4 BERT-Tiny + Knowledge v1 (17.6 MB, in the repository), used when the DeBERTa weights are missing
Each prediction stores the version of the model that made it.

NFR-10: the classifier sits behind this one interface (status, predict, predict_batch). The platform keeps
working without it: if PyTorch is not installed, the weights are missing or their SHA-256 is wrong, the status
says why and applications are processed without a fit prediction.
"""
import hashlib
import json
import logging
import threading
import time
import urllib.request
from dataclasses import dataclass
from pathlib import Path

from . import config

log = logging.getLogger("hiremind.fit")

CARD = json.loads((config.MODEL_DIR / "fit_model.json").read_text())
LABELS: list[str] = CARD["labels"]
MODELS: list[dict] = CARD["models"]
RETRY_AFTER_S = 60  # a failed load (for example no internet for the first tokenizer download) is retried after this


@dataclass
class FitResult:
    label: str
    probabilities: dict[str, float]
    needs_hr_review: bool
    model_version: str


def job_text(job) -> str:
    """The job side of the pair: title, description and required skills, like a posted job description."""
    parts = [job.title or "", job.description or ""]
    if job.required_skills:
        parts.append("Required skills: " + ", ".join(job.required_skills))
    return "\n".join(p for p in parts if p)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def _knowledge_line(cv: str, job: str) -> str:
    from .fit_input.knowledge_v1_ORIGINAL import features, knowledge_line
    return knowledge_line(features(cv, job))


class _TorchBackend:
    """Loads the pinned tokenizer and architecture, then the verified weights, on CPU, and builds the model's
    input exactly as in training: Knowledge v1 line in front of the job text, plus evidence selection for DeBERTa."""

    def __init__(self, card: dict, weights: Path):
        import torch
        from transformers import AutoConfig, AutoModelForSequenceClassification, AutoTokenizer

        name, rev = card["base_model"], card["base_revision"]
        self.card, self.torch = card, torch
        self.tok = AutoTokenizer.from_pretrained(name, revision=rev)
        cfg = AutoConfig.from_pretrained(name, revision=rev, num_labels=len(LABELS))
        self.model = AutoModelForSequenceClassification.from_config(cfg, attn_implementation="eager")
        state = torch.load(weights, map_location="cpu", weights_only=True)
        self.model.load_state_dict(state, strict=True)
        self.model.eval()

    def inputs(self, cv: str, job: str) -> tuple[str, str]:
        kl = _knowledge_line(cv, job) + "\n"
        if self.card["input"] == "knowledge":
            return cv, kl + job
        # "knowledge+evidence": B4 evidence selection, leaving room for the knowledge line (c_stage2_deberta_gpu.py)
        from .fit_input import b4_select
        from .fit_input.structured_extractor import structure_pair
        b4_select.MAXLEN = self.card["max_length"]
        reserve = len(self.tok(kl, add_special_tokens=False)["input_ids"])
        sel = b4_select.select_pair(cv, job, self.tok, structure_pair("pair", cv, job), None, reserve=reserve)
        tcv, tjob = b4_select.assemble(cv, job, sel)
        return tcv, kl + tjob

    def __call__(self, pairs: list[tuple[str, str]]) -> list[list[float]]:
        built = [self.inputs(cv or "", job or "") for cv, job in pairs]
        enc = self.tok([b[0] for b in built], [b[1] for b in built], truncation=self.card["truncation"],
                       max_length=self.card["max_length"], padding=self.card["padding"], return_tensors="pt")
        enc = {k: v for k, v in enc.items() if k in ("input_ids", "attention_mask", "token_type_ids")}
        if self.card["input"] != "knowledge":
            enc.pop("token_type_ids", None)  # DeBERTa was trained with input_ids and attention_mask only
        with self.torch.inference_mode():
            return self.model(**enc).logits.float().softmax(dim=-1).tolist()


_lock = threading.Lock()
_state: dict = {"backend": None, "card": None, "error": None, "failed_at": None, "skipped": []}


def weights_path(card: dict) -> Path:
    return config.MODEL_DIR / card["weights_file"]


def _candidates() -> list[tuple[dict, Path]]:
    """FIT_WEIGHTS (tests, or a copy kept elsewhere) replaces the first model's file and turns the fallback off."""
    if config.FIT_WEIGHTS:
        return [(MODELS[0], config.FIT_WEIGHTS)]
    return [(m, weights_path(m)) for m in MODELS]


def _load_one(card: dict, path: Path):
    if not path.exists():
        hint = " (run: python -m app.cli fetch-model)" if card.get("weights_parts") else ""
        raise RuntimeError(f"Weights file not found: {path.name}{hint}")
    digest = sha256_file(path)
    if digest != card["weights_sha256"]:
        raise RuntimeError(f"Weights SHA-256 does not match the model card ({digest[:12]}…); refusing to load")
    try:
        import torch  # noqa: F401
        import transformers  # noqa: F401
    except ImportError:
        raise RuntimeError("PyTorch is not installed; run: pip install -r requirements-model.txt") from None
    return _TorchBackend(card, path)


def _load():
    skipped = []
    for card, path in _candidates():
        try:
            backend = _load_one(card, path)
            return backend, card, skipped
        except Exception as e:
            skipped.append(f"{card['name']}: {str(e) or type(e).__name__}")
            log.warning("Fit model %s not used: %s", card["name"], skipped[-1])
    raise RuntimeError("; ".join(skipped))


def _backend():
    if _state["backend"] is not None:
        return _state["backend"]
    if not config.FIT_ENABLED:
        _state["error"] = "Disabled by FIT_MODEL=off"
        return None
    with _lock:
        failed_at = _state["failed_at"]
        if _state["backend"] is None and (failed_at is None or time.monotonic() - failed_at > RETRY_AFTER_S):
            try:
                started = time.perf_counter()
                backend, card, skipped = _load()
                _state.update(backend=backend, card=card, skipped=skipped, error=None)
                log.info("Fit classifier %s loaded in %.1f s", model_version(), time.perf_counter() - started)
            except Exception as e:  # any failure leaves the platform working without the classifier
                _state["error"], _state["failed_at"] = str(e) or type(e).__name__, time.monotonic()
                log.warning("Fit classifier unavailable: %s", _state["error"])
    return _state["backend"]


def active_card() -> dict:
    """The model in use, or the preferred one while nothing is loaded."""
    return _state["card"] or MODELS[0]


def model_version(card: dict | None = None) -> str:
    card = card or active_card()
    return f"{card['name']} ({card['weights_sha256'][:8]})"


def review_threshold() -> float:
    return active_card()["review_threshold"]


def review_flag(p_good: float) -> bool:
    return p_good >= review_threshold()


def set_backend(fn, card: dict | None = None) -> None:
    """Tests: replace the model with a function (list of (cv, job) pairs -> list of probability lists)."""
    _state.update(backend=fn, card=card or MODELS[0], error=None, failed_at=None, skipped=[])


def reset() -> None:
    _state.update(backend=None, card=None, error=None, failed_at=None, skipped=[])


def status() -> dict:
    available = _backend() is not None
    return {"available": available, "model": model_version(), "labels": LABELS,
            "review_threshold": review_threshold(), "reason": None if available else _state["error"],
            "fallback_reason": "; ".join(_state["skipped"]) or None if available else None,
            "preferred_model": MODELS[0]["name"]}


def predict_batch(pairs: list[tuple[str, str]]) -> list[list[float]]:
    backend = _backend()
    if backend is None:
        raise RuntimeError(_state["error"] or "Fit classifier unavailable")
    return backend(pairs)


def predict(cv_text: str, job_text_: str) -> FitResult:
    probs = predict_batch([(cv_text, job_text_)])[0]
    best = max(range(len(LABELS)), key=lambda i: probs[i])
    return FitResult(label=LABELS[best], probabilities=dict(zip(LABELS, probs)),
                     needs_hr_review=review_flag(probs[LABELS.index("Good Fit")]), model_version=model_version())


def fetch_weights(card: dict | None = None) -> Path:
    """Download a model's weights (published in parts under 100 MB), join them, and keep the file only if its
    SHA-256 matches the model card. Used by: python -m app.cli fetch-model"""
    card = card or MODELS[0]
    path = weights_path(card)
    if path.exists() and sha256_file(path) == card["weights_sha256"]:
        print(f"{path.name}: already present and verified")
        return path
    tmp = path.with_suffix(".download")
    with open(tmp, "wb") as out:
        for i, url in enumerate(card["weights_parts"]):
            print(f"{path.name}: part {i + 1} of {len(card['weights_parts'])}", flush=True)
            with urllib.request.urlopen(url, timeout=120) as r:
                while block := r.read(1 << 20):
                    out.write(block)
    digest = sha256_file(tmp)
    if digest != card["weights_sha256"]:
        tmp.unlink()
        raise RuntimeError(f"Downloaded weights have SHA-256 {digest[:12]}…, expected {card['weights_sha256'][:12]}…")
    tmp.replace(path)
    print(f"{path.name}: downloaded and verified ({path.stat().st_size / 1e6:.0f} MB)")
    return path
