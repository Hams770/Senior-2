# 04 · Knowledge line (Knowledge v1)

**Idea.** The model reads at most 512 tokens, but a CV–job pair has about 1,563. Before truncation, a short line is
computed from the **full** texts with the platform's skill vocabulary and put in front of the job description, for
example: `Skills check: 2 of 3 required skills found; found: python, sql; missing: excel.` (plus years of experience
on each side when both are stated). Model, settings and split are unchanged (BERT-Tiny, 512 tokens, 3 epochs, lr 1e-4).

Method (CS4085 lecture "Structuring Deep Learning Projects"): one change per arm against a matched control, criteria
fixed before running (GF recall ≥ +2.0, accuracy ≥ +1.0, macro-F1 ≥ −1.0), 3-seed pilot, then 8 seeds to decide,
validation only. Runs in GitHub Actions on CPU (`code/knowledge.workflow.yml`, driven by `code/experiment.json`), with
the HireMind-DL training code at commit 1f22f34.

| Run (folder in `results/`) | What | Result |
|---|---|---|
| 20261117T105915 | knowledge vs control, seeds 42–44, with training accuracy | knowledge +2.55 accuracy, +10.50 GF recall; training accuracy only ~70%, so the model underfits (bias) |
| 20261117T120019 | bias knobs: BERT-Mini, 6 epochs | BERT-Mini: −1.81 accuracy, not adopted |
| 20261117T122609 | 6 epochs, 8 seeds | 57.57 / 39.14 vs 56.79 / 36.85: accuracy +0.78 is below the +1.0 criterion, not adopted |
| 20261117T124714 | per-pair predictions for error analysis | `error_analysis.md` |
| 20261117T130749 | knowledge v2 (non-technical vocabulary), 8 seeds | 56.43 / 38.37 vs 56.79 / 36.72: accuracy fell, not adopted |

**Decision (8 seeds, validation):** knowledge 56.79 accuracy / 48.59 macro-F1 / 36.85 GF recall / 43.66 GF precision
against control 54.21 / 44.78 / 28.59 / 37.54. Seeds better: accuracy 8/8, macro-F1 7/8, GF recall 6/8 (paired
p ≈ 0.01, 0.02, 0.13). **Adopted.** An ensemble of the seeds lowered GF recall (37% → 28%) and was not adopted.

**What the error analysis and signal check showed.** 99% of pairs exceed 512 tokens. In training, Good Fit pairs have
30% of the job's required skills found, Potential Fit 39% (`results/knowledge_signal.json`), so the labels do not
simply follow skill coverage. About 38% of missed Good Fit pairs are accounting jobs and 13% Salesforce jobs.

`Knowledge_update_17Nov_Arabic.pdf` is the team summary of this work (Arabic). The validation prediction files
contain IDs, labels and probabilities only; the job-title column was removed to keep dataset text out of the repository.
