"""FR-09 with the real weights (runs only where requirements-model.txt is installed, as in CI, which also runs
python -m app.cli fetch-model first, so the final DeBERTa model is the one tested)."""
import statistics
import time

import pytest

pytest.importorskip("torch")
pytest.importorskip("transformers")

from app import config, fit_model  # noqa: E402
from cvfiles import CV_LINES  # noqa: E402

JOB = ("Data Analyst\nTurn sales data into weekly reports and dashboards for store managers.\n"
       "Required skills: sql, python, excel")


@pytest.fixture()
def real(monkeypatch):
    monkeypatch.setattr(config, "FIT_ENABLED", True)
    fit_model.reset()
    st = fit_model.status()
    assert st["available"], st["reason"]
    assert st["model"].startswith("M7_deberta_kev_D1_s46"), st  # the final model, not the fallback
    return fit_model


def test_real_model_gives_three_probabilities(real):
    r = real.predict("\n".join(CV_LINES), JOB)
    assert set(r.probabilities) == {"No Fit", "Potential Fit", "Good Fit"}
    assert abs(sum(r.probabilities.values()) - 1) < 1e-5
    print("Sara vs Data Analyst:", r)


def test_real_model_is_deterministic(real):
    a = real.predict("\n".join(CV_LINES), JOB).probabilities
    b = real.predict("\n".join(CV_LINES), JOB).probabilities
    assert a == b


def test_real_model_latency(real):
    cv = "\n".join(CV_LINES) * 10  # longer than 512 tokens, so evidence selection runs
    times = []
    for _ in range(30):
        t = time.perf_counter()
        real.predict(cv, JOB)
        times.append(1000 * (time.perf_counter() - t))
    p95 = sorted(times)[int(0.95 * len(times)) - 1]
    print(f"median {statistics.median(times):.1f} ms, p95 {p95:.1f} ms")
    assert p95 < 3000


def test_fallback_model_loads_and_predicts(monkeypatch):
    """Without the DeBERTa file, the platform falls back to BERT-Tiny + Knowledge (shipped in the repository)."""
    monkeypatch.setattr(config, "FIT_ENABLED", True)
    monkeypatch.setattr(fit_model, "MODELS", fit_model.MODELS[1:])
    fit_model.reset()
    st = fit_model.status()
    assert st["available"] and st["model"].startswith("M4_bert_tiny_knowledge_s42"), st
    r = fit_model.predict("\n".join(CV_LINES), JOB)
    assert abs(sum(r.probabilities.values()) - 1) < 1e-5
    print("fallback, Sara vs Data Analyst:", r)
