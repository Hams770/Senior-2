# Results of every experiment

All numbers in %. GF = Good Fit. Validation = 1,162 pairs; test = 1,759 pairs (458 Good Fit).
Mean over seeds unless a seed is named. Source files are linked in each folder.

## 1. Main line on validation

| Step | Model | Labels | Seeds | Accuracy | Macro-F1 | GF recall | GF precision | Potential recall | Folder |
|---|---|---|---|---|---|---|---|---|---|
| Start | M0 BERT-Tiny, 256 tokens | D0 | 3 | 52.50 | 40.01 | 16.96 | 32.78 | – | 02 |
| Longer input | M0 BERT-Tiny, 512 tokens | D0 | 3 | 54.33 | 45.36 | 31.72 | 37.18 | – | 02 |
| Control for knowledge | M0, 512 tokens | D0 | 8 | 54.21 | 44.78 | 28.59 | 37.54 | – | 04 |
| Knowledge line | BERT-Tiny + Knowledge v1 (M4) | D0 | 8 | 56.79 | 48.61 | 36.72 | 43.68 | 29.68 | 04, 06 |
| Evidence selection | M4 + evidence | D0 | 8 | 56.30 | 48.69 | 41.52 | 42.99 | 27.76 | 06 |
| Larger encoder | DistilBERT + knowledge + evidence, 512 | D1 | 8 | 56.26 | 49.17 | 35.99 | 46.94 | 33.76 | 06 |
| **Final** | **DeBERTa-v3-small + knowledge + evidence, 512** | **D1** | **8** | **57.23** | **49.73** | **39.45** | **48.55** | **32.61** | **07** |

D0 = original labels. D1 = D0 plus 255 corrections from the two-reviewer review of 400 training pairs (training split only).
The knowledge-line row is Mervat's reproduction (A1); the first run gave 56.79 / 48.59 / 36.85 / 43.66 (seed 45 differs for a documented reason).
The 8-seed control row is from the CI run log of 17 Nov; its per-run files were not published.

**DeBERTa is the only setting that passes the selection rule on the mean of 8 seeds:** accuracy +0.44, GF recall +2.73,
GF precision +4.87, macro-F1 +1.12, Potential recall +2.93 against M4. The gain is small next to the variation between
seeds (GF recall SD 14.7), so it is a modest, not a proven, improvement.

## 2. Every model of the supervisor's plan (validation)

| Model | Labels | Seeds | Accuracy | Macro-F1 | GF recall | GF precision | Potential recall |
|---|---|---|---|---|---|---|---|
| M1 LogReg, TF-IDF | D0 | 1 | 51.55 | 35.34 | 9.00 | 48.15 | 16.67 |
| M2 LinearSVC, TF-IDF | D0 | 1 | 50.86 | 39.34 | 13.84 | 38.83 | 26.19 |
| M3 XGBoost, structured features | D0 | 8 | 54.83 | 43.49 | 14.23 | 45.61 | 36.27 |
| M6 MiniLM + LogReg | D0 | 1 | 54.65 | 48.71 | 24.22 | 51.85 | 53.40 |
| M1 LogReg, TF-IDF | D1 | 1 | 51.64 | 34.83 | 6.23 | 54.55 | 19.39 |
| M2 LinearSVC, TF-IDF | D1 | 1 | 50.17 | 37.49 | 10.03 | 35.80 | 26.19 |
| M3 XGBoost, structured features | D1 | 8 | 55.56 | 43.23 | 11.29 | 59.94 | 39.12 |
| M4 E0 (baseline) | D0 | 8 | 56.79 | 48.61 | 36.72 | 43.68 | 29.68 |
| M4 E1 | D1 | 8 | 56.12 | 47.04 | 24.91 | 48.65 | 35.12 |
| M4 + evidence (E2) | D0 | 8 | 56.30 | 48.69 | 41.52 | 42.99 | 27.76 |
| M4 + evidence (E2) | D1 | 8 | 56.12 | 47.58 | 24.91 | 50.96 | 38.27 |
| M5 DistilBERT plain, 384 | D0 | 1 | 50.60 | 39.32 | 12.46 | 32.43 | 30.95 |
| M5 + knowledge (E0), 384 | D0 | 4 | 50.30 | 37.10 | 17.65 | 35.25 | 16.92 |
| M5 + knowledge (E1), 384 | D1 | 4 | 50.77 | 39.54 | 20.33 | 37.45 | 24.74 |
| M5 + knowledge + evidence (E2), 384 | D0 | 8 | 54.04 | 45.90 | 40.40 | 44.21 | 23.17 |
| M5 + knowledge + evidence (E2), 384 | D1 | 8 | 54.82 | 46.19 | 38.75 | 45.37 | 22.19 |
| M5 + knowledge (E0), 512 | D0 | 3 | 52.15 | 43.21 | 18.92 | 35.07 | 36.28 |
| M5 + knowledge (E1), 512 | D1 | 3 | 53.53 | 45.02 | 22.95 | 37.43 | 36.39 |
| M5 + knowledge + evidence (E2), 512 | D0 | 8 | 54.91 | 47.63 | 37.63 | 42.88 | 29.80 |
| M5 + knowledge + evidence (E2), 512 | D1 | 8 | 56.26 | 49.17 | 35.99 | 46.94 | 33.76 |
| M8 hybrid, full | D0 | 1 | 53.96 | 45.48 | 32.87 | 42.22 | 25.17 |
| M8 minus evidence | D0 | 1 | 52.32 | 42.95 | 24.22 | 45.16 | 26.19 |
| M8 minus knowledge | D0 | 1 | 53.01 | 44.59 | 38.41 | 36.75 | 20.41 |
| M8 minus structured features | D0 | 1 | 54.13 | 49.02 | 48.79 | 41.23 | 30.61 |
| M7 DeBERTa + knowledge (E0) | D0 | 3 | 53.56 | 44.11 | 29.41 | 37.38 | 25.62 |
| M7 DeBERTa + knowledge (E1) | D1 | 3 | 55.79 | 48.47 | 39.22 | 42.76 | 28.80 |
| M7 DeBERTa + knowledge + evidence (E2) | D0 | 8 | 55.38 | 49.12 | 40.62 | 42.29 | 34.74 |
| **M7 DeBERTa + knowledge + evidence (E2)** | **D1** | **8** | **57.23** | **49.73** | **39.45** | **48.55** | **32.61** |

M8 re-run on seeds 43–45 (GPU): full 53.07 accuracy / 28.14 GF recall; without knowledge 54.10 / 44.64; without
structured features 52.93 / 27.68.

## 3. Test split (each model run once, after it was chosen)

| Model | Seed | Accuracy | Macro-F1 | GF recall | GF precision | Potential recall | No Fit recall | Folder |
|---|---|---|---|---|---|---|---|---|
| M0 BERT-Tiny, 256 (CS4085) | 42 | 46.33 | 37.89 | 15.07 | 19.94 | 28.38 | 72.35 | 05 |
| M0 BERT-Tiny, 512 | 42 | 48.04 | 41.33 | 34.28 | 32.91 | 21.85 | 68.96 | 05 |
| BERT-Tiny + Knowledge v1, 512 | 42 | 49.29 | 43.21 | 39.08 | 35.24 | 23.42 | 68.14 | 05 |
| **DeBERTa + knowledge + evidence, D1** | **46** | **48.21** | **45.11** | **36.90** | **33.73** | **40.77** | **58.11** | **07** |

How to read it:
- Every model is lower on test than on validation: the validation CVs also appear in training (1,157 of 1,162, with
  other jobs), while the test has its own job groups, and validation was used for the choices.
- On test, DeBERTa and BERT-Tiny + Knowledge are close: DeBERTa is 1.1 lower in accuracy and 2.2 lower in GF recall,
  but 1.9 higher in macro-F1 and 17.4 higher in Potential recall. It is more balanced across the three classes and does
  not push most pairs to No Fit. Each test number comes from one seed, and these differences are within the
  seed-to-seed variation.
- DeBERTa was chosen on validation before its test run, so the test result is reported as it is and does not change the
  choice. Always predicting No Fit would give 48.72% accuracy on this test set (macro-F1 21.84), so macro-F1 and the
  per-class recalls are the meaningful numbers.
- DeBERTa seed 46 is the best of its 8 seeds on validation (accuracy 59.12, GF recall 59.52), so its validation numbers
  are optimistic. The configuration's level is the 8-seed mean in section 1; seed 46's honest estimate is its test run.

## 4. HR review flag of the served model

The platform flags a candidate "possible Good Fit, HR review" when P(Good Fit) ≥ the threshold, even if Good Fit is not
the top class. For DeBERTa seed 46 (validation predictions in `07_deberta_m7_rawan/runs/M7_deberta_kev_D1_s46/`):

| Threshold | Candidates sent to HR | GF caught | GF among flagged |
|---|---|---|---|
| 0.30 | 36.7 | 67.8 | 45.9 |
| **0.35 (chosen)** | **33.5** | **64.0** | **47.6** |
| 0.40 | 29.6 | 57.8 | 48.5 |
| 0.45 | 24.4 | 51.6 | 52.5 |

The team's earlier rule (highest threshold that still catches at least half of the Good Fit pairs on validation) gives
0.45 for seed 46. Seed 46 is the most optimistic seed (its test GF recall is 36.90 against 59.52 on validation), and the
same rule gives anything from 0.10 to 0.475 on the other seeds, so 0.45 would probably catch fewer than half of the
Good Fit candidates on new data. The team chose 0.35 as a safety margin. It was chosen on validation only; the test
split was not used.
