# 03 · Experiments before the supervisor's plan (V3–V8.3 and follow-ups)

Many ways to raise Good Fit recall were explored before the plan. They are documented in the diagnostic report for Dr. Naila
(`Technical_Diagnostic_for_Dr_Naila.pdf`, 19 Nov 2026), which also describes the data cleaning and the split.

**Before the knowledge line**

| Experiment | Result | Outcome |
|---|---|---|
| 256 → 512 tokens (seed 42) | accuracy 55.59 → 56.45, GF recall 23.88 → 43.60 | adopted (folder 02) |
| Class weights | accuracy 57.92, GF recall 32.18 | both targets not improved together |
| Evidence selection V8 / V8.1 | did not improve both metrics | not adopted |
| Ordinal loss (160-step pilot) | no gain over the matched control | not adopted |
| V3–V6 label-review tooling | 52 proposed label changes, not signed off | superseded by the two-reviewer review in folder 06 |
| V8.2 / V8.3 pairwise contrasts | preparation only, not trained to a result | not adopted |

**After the knowledge line** (exploratory, validation, seed 42 only; reference: knowledge v1 seed 42, accuracy 57.40, GF recall 36.68)

| Experiment | Accuracy | GF recall | Note |
|---|---|---|---|
| Negation / optional-aware extraction | 55.94 | 30.80 | both targets lower |
| Job-relevant CV evidence moved first | 55.51 | 43.60 | Potential recall fell 36.40 → 15.65 |
| Degree / certification / role cues | 57.06 | 26.64 | extra HR-style text did not help |
| Down-weight 248 suspect labels | 56.45 | 40.14 | accuracy, precision and macro-F1 fell |
| Grouped calibration (no retraining) | 56.89 | 45.68 | validation-only, accuracy fell |

Label audit: five job-group out-of-fold models scored all 4,993 training rows; Cleanlab flagged 1,949 (39.0%) for
review priority, which are not confirmed errors. This led to the 400-pair human review of the supervisor's plan
(folder 06, A4).
