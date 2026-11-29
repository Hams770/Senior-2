# 07 · M7 DeBERTa-v3-small (final model), by Rawan

**Model.** `microsoft/deberta-v3-small` with a 3-class head, 512 tokens. Input as in the plan's E2: the Knowledge v1
line in front of the job text, and B4 evidence selection (the sentences with requirements and matching CV evidence
instead of the head of each text). Trained on D1 labels. AdamW, learning rate 3e-5, batch 16, 5 epochs, fp16, T4 GPU;
best epoch by validation macro-F1. 22 trainings (`code/c_stage2_deberta_gpu.py`, every run in `runs/`, summary
`deberta_512_all_runs.csv`, report `DeBERTa_512_Independent_Research_Brief.pdf`).

| Configuration | Labels | Seeds | Accuracy | Macro-F1 | GF recall | GF precision | Potential recall |
|---|---|---|---|---|---|---|---|
| knowledge (E0) | D0 | 3 | 53.56 | 44.11 | 29.41 | 37.38 | 25.62 |
| knowledge (E1) | D1 | 3 | 55.79 | 48.47 | 39.22 | 42.76 | 28.80 |
| knowledge + evidence (E2) | D0 | 8 | 55.38 | 49.12 | 40.62 | 42.29 | 34.74 |
| **knowledge + evidence (E2)** | **D1** | **8** | **57.23** | **49.73** | **39.45** | **48.55** | **32.61** |
| BERT-Tiny + Knowledge v1 (reference) | D0 | 8 | 56.79 | 48.61 | 36.72 | 43.68 | 29.68 |

The last DeBERTa configuration is the only setting of the whole project that passes the selection rule on the mean of
8 seeds. The gain is small next to seed variation (GF recall ranges 21.5–59.5 across the 8 seeds, SD 14.7). In 6 of the
8 D1 runs the best epoch was the last one, so longer training might still change the result. **Dr. Naila adopted this
configuration as the final model.**

**Served seed: 46** (`M7_deberta_kev_D1_s46_best.pt`, SHA-256 `4a3bdaf3696209d8ce82a9ff94e82c1749168f8f5192dacba02150f768c5d512`,
568 MB). Seed 46 is the best of the 8 seeds on validation (accuracy 59.12, GF recall 59.52), so those two numbers
overstate the model; the configuration's level is the 8-seed mean above, and seed 46's own honest estimate is its test
run. Seed 44 is the seed closest to the mean.

**Test, run once** (`TEST_PLAN.md` committed before the run; the script first reproduced the validation result exactly):

| Model | Seed | Accuracy | Macro-F1 | GF recall | GF precision | Potential recall | No Fit recall |
|---|---|---|---|---|---|---|---|
| DeBERTa + knowledge + evidence, D1 | 46 | 48.21 | 45.11 | 36.90 | 33.73 | 40.77 | 58.11 |
| BERT-Tiny + Knowledge v1 (folder 05) | 42 | 49.29 | 43.21 | 39.08 | 35.24 | 23.42 | 68.14 |

Correction to `test_s46/TEST_RESULT.md` and `README_original.md`: they say the BERT-Tiny + Knowledge model has no test
number and compare with older models without the knowledge line. It does have one (folder 05, row above), and that is
the matched comparison: same test split, 512 tokens, knowledge line, one run each. The two models are close on test;
DeBERTa is more balanced across the three classes. `TEST_PLAN.md` was written when BERT-Tiny was still the main model;
the supervisor adopted DeBERTa afterwards.

**Weights.** All 22 runs: GitHub release `deberta-512-weights-v1` of RAWANKHOJAH/HireMind-DeBERTa-512 (checksums in
`runs/deberta_512_weights_manifest.json`) and Rawan's Drive folder `HireMind_DeBERTa_512/weights`. Seeds 44 and 46 are
also in that repository's `weights/` folder, split into parts under 100 MB. The platform downloads seed 46 and checks
its SHA-256 before use (`backend/app/fit_model.py`).

**HR review flag:** P(Good Fit) ≥ 0.35, chosen on validation (`../RESULTS.md`, section 4).
