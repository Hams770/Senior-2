# Test-set result of the approved DeBERTa model (single run)

Run once on 29 Nov 2026, following `../TEST_PLAN.md` (committed before the run). Nothing was changed, re-run or re-selected after the result.

**Check first:** the script reproduced the recorded validation result exactly (accuracy 59.12, macro-F1 53.23, Good Fit recall 59.52, same confusion matrix), so the test inputs were built the same way as in training.

| Split | Pairs | Accuracy | Macro-F1 | Good Fit recall | Good Fit precision | Potential recall | No Fit recall |
|---|---|---|---|---|---|---|---|
| Validation (used for the choice) | 1,162 | 59.12 | 53.23 | 59.52 | 48.31 | 27.89 | 74.78 |
| **Test (single run)** | **1,759** | **48.21** | **45.11** | **36.90** | **33.73** | **40.77** | **58.11** |

Test confusion matrix (rows = true, columns = predicted; No Fit, Potential Fit, Good Fit): [[498, 158, 201], [132, 181, 131], [144, 145, 169]]. Test classes: 857 No Fit, 444 Potential Fit, 458 Good Fit.

**Reading the result.**
- The test score is clearly lower than validation (accuracy −10.9, macro-F1 −8.1, Good Fit recall −22.6). This is expected: the validation numbers were used to choose the epoch and the seed (seed 46 is the best of 8), and 1,157 of the 1,162 validation CVs also appear in TRAIN, while the test set has its own job groups.
- Accuracy alone is not informative here: always predicting No Fit would give 48.72% on this test set (but a macro-F1 of only 21.84). Macro-F1 and the per-class recalls are the meaningful numbers.
- For context only (different, older models): the team's earlier BERT-Tiny models without the Knowledge line scored 45.3–47.6% accuracy, 31.9–33.7 macro-F1 and 12.5–16.2 Good Fit recall on this test set (means over 3 seeds). These are not the frozen BERT-Tiny + Knowledge baseline, which has no test number, so this is not a matched comparison and is not used to choose a model.
- The project's main (frozen) model is unchanged: BERT-Tiny + Knowledge v1.
