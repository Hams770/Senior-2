"""FR-09 integration check: the platform's own classifier code must reproduce the recorded validation results of
every model it can serve (the final DeBERTa model and the BERT-Tiny + Knowledge fallback).

    git clone https://github.com/Hams770/HireMind-DL ../HireMind-DL
    pip install -r backend/requirements.txt -r backend/requirements-model.txt pandas==2.2.3 scikit-learn==1.6.1 huggingface-hub==0.30.2
    (cd backend && python -m app.cli fetch-model)
    python evaluation/fr09_fit/verify_fit_model.py --dl ../HireMind-DL

It downloads the pinned dataset, rebuilds the frozen validation split with the DL repository's code, runs every pair
through backend/app/fit_model.py (the code and input pipeline the platform uses), and compares the result with the
numbers recorded in backend/models/fit_model.json. It also shows how the HR review threshold behaves on validation,
where it is chosen. The test split is not read here: each model was run on it once, and those results are recorded
in the model card and in experiments/RESULTS.md.
Writes test-results/fit_model_report.md and fit_model_report.json; exits with an error if a model does not reproduce.
"""
import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np
from sklearn.metrics import confusion_matrix, f1_score

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "backend"))

# DeBERTa was trained and checked on a GPU in fp16; on CPU in fp32 a few borderline pairs can change class.
TOLERANCE = {"M7_deberta_kev_D1_s46": 0.5, "M4_bert_tiny_knowledge_s42": 0.05}


def run(pairs, fit_model, batch=16):
    probs = []
    for i in range(0, len(pairs), batch):
        probs.extend(fit_model.predict_batch(pairs[i:i + batch]))
    return np.array(probs)


def metrics(y, probs):
    pred = probs.argmax(1)
    cm = confusion_matrix(y, pred, labels=[0, 1, 2])
    return {"rows": int(len(y)), "accuracy": 100 * float((pred == y).mean()),
            "macro_f1": 100 * float(f1_score(y, pred, labels=[0, 1, 2], average="macro", zero_division=0)),
            "good_fit_recall": 100 * float(cm[2, 2] / max(cm[2].sum(), 1)),
            "good_fit_precision": 100 * float(cm[2, 2] / max(cm[:, 2].sum(), 1)), "confusion": cm.tolist()}


def flag_stats(y, probs, t):
    flagged = probs[:, 2] >= t
    good = y == 2
    return {"threshold": round(float(t), 3), "flagged_share": 100 * float(flagged.mean()),
            "good_fit_caught": 100 * float(flagged[good].mean()),
            "good_fit_among_flagged": 100 * float(good[flagged].mean()) if flagged.any() else 0.0}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dl", required=True, help="path to a clone of github.com/Hams770/HireMind-DL")
    ap.add_argument("--out", default=str(ROOT / "test-results"))
    a = ap.parse_args()
    sys.path.insert(0, str(Path(a.dl).resolve() / "src"))
    from hiremind_dl import load_config
    from hiremind_dl.data import download_raw, load_manifest, read_raw, split_frame

    from app import config, fit_model
    config.FIT_ENABLED = True
    cfg = load_config(Path(a.dl) / "configs" / "experiment.json")
    raw = {"train": read_raw(download_raw(cfg, "train"))}
    d = split_frame(raw, load_manifest(cfg), "validation", cfg["dataset"]["rows"]["validation"])
    pairs, y = list(zip(d.resume_text, d.job_description_text)), d.label_id.to_numpy()

    report, failures, all_models = {"validation_pairs": int(len(y)), "models": {}}, [], list(fit_model.MODELS)
    for card in all_models:
        fit_model.MODELS[:] = [card]  # load this model only
        fit_model.reset()
        st = fit_model.status()
        if not st["available"]:
            failures.append(f"{card['name']}: not available ({st['reason']})")
            continue
        started = time.perf_counter()
        probs = run(pairs, fit_model)
        secs = time.perf_counter() - started
        m = metrics(y, probs)
        rec = card["recorded_results"]
        diff = abs(m["accuracy"] - rec["validation_accuracy"])
        ok = diff <= TOLERANCE[card["name"]]
        if not ok:
            failures.append(f"{card['name']}: validation accuracy {m['accuracy']:.2f}, recorded {rec['validation_accuracy']}")
        report["models"][card["name"]] = {
            "model": fit_model.model_version(), **m, "recorded": {k: rec[k] for k in rec if k.startswith("validation")},
            "accuracy_difference": round(diff, 2), "reproduced": ok, "same_confusion": m["confusion"] == rec.get("validation_confusion"),
            "seconds": round(secs, 1), "ms_per_pair": round(1000 * secs / len(y), 1),
            "review_threshold": card["review_threshold"],
            "threshold_options": [flag_stats(y, probs, t) for t in np.arange(0.20, 0.501, 0.05)]}
        print(card["name"], {k: report["models"][card["name"]][k] for k in ("accuracy", "macro_f1", "good_fit_recall", "accuracy_difference", "same_confusion", "ms_per_pair")}, flush=True)
    fit_model.MODELS[:] = all_models

    lines = [f"# FR-09: the platform's code reproduces each model ({report['validation_pairs']} validation pairs)", "",
             "| Model | Accuracy % (recorded) | Macro-F1 % (recorded) | Good Fit recall % (recorded) | Same confusion matrix | CPU ms per pair | Reproduced |",
             "|---|---|---|---|---|---|---|"]
    for n, r in report["models"].items():
        rc = r["recorded"]
        lines.append(f"| {r['model']} | {r['accuracy']:.2f} ({rc['validation_accuracy']}) | {r['macro_f1']:.2f} ({rc['validation_macro_f1']}) | "
                     f"{r['good_fit_recall']:.2f} ({rc['validation_good_fit_recall']}) | {r['same_confusion']} | {r['ms_per_pair']} | {r['reproduced']} |")
    for n, r in report["models"].items():
        lines += ["", f"HR review threshold options for {n} (validation; configured: {r['review_threshold']}):", "",
                  "| P(Good Fit) ≥ | Sent to HR % | Good Fit caught % | Good Fit among flagged % |", "|---|---|---|---|"]
        lines += [f"| {o['threshold']} | {o['flagged_share']:.1f} | {o['good_fit_caught']:.1f} | {o['good_fit_among_flagged']:.1f} |"
                  for o in r["threshold_options"]]
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "fit_model_report.json").write_text(json.dumps(report, indent=2))
    (out / "fit_model_report.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    if failures:
        sys.exit("NOT REPRODUCED: " + "; ".join(failures))


if __name__ == "__main__":
    main()
