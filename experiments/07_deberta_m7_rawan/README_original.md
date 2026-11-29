# HireMind: DeBERTa-v3-small at 512 tokens

DeBERTa-v3-small taken through the supervisor's plan steps for the HireMind CV–job matching model (No Fit / Potential Fit / Good Fit), with the full 512-token input: Knowledge v1 with B4 evidence selection (E2) on the original labels (D0) and the reviewed labels (D1), 8 seeds each, and Knowledge v1 only (E0, E1), 3 seeds each. 22 trainings in total, on GPU, 5 epochs.

**Start with `DeBERTa_512_Independent_Research_Brief.pdf`** (2 pages: the main result, the five-metric check, the study design, all configuration results, what improved and what remains uncertain, and the recommendation).

## Result in one paragraph
**DeBERTa-v3-small + Knowledge v1 + B4 evidence, trained on D1 at 512 tokens, is the first configuration that meets the preset selection rule on the mean over 8 seeds:** accuracy 57.23 vs 56.79 for the BERT-Tiny + Knowledge baseline, Good Fit recall 39.45 vs 36.72, and higher Good Fit precision (48.55 vs 43.68), macro-F1 (49.73 vs 48.61) and Potential recall (32.61 vs 29.68). The margin is small and within the seed-to-seed spread, so it is a candidate to confirm on data not used for any choice. **Approved model: seed 46** of this configuration, [`M7_deberta_kev_D1_s46_best.pt`](https://github.com/RAWANKHOJAH/HireMind-DeBERTa-512/releases/download/deberta-512-weights-v1/M7_deberta_kev_D1_s46_best.pt) (also in `weights/`): accuracy 59.12, Good Fit recall 59.52, Good Fit precision 48.31, macro-F1 53.23, Potential recall 27.89; it passes the selection rule on its own. As a single seed chosen on validation, its scores are above the configuration's 8-seed mean, which remains the expected level; seed 44 is the seed closest to that mean.

| File | Content |
|---|---|
| `DeBERTa_512_Independent_Research_Brief.pdf` | The report |
| `deberta_512_all_runs.csv` | Every training (22): configuration, seed, best epoch, the five metrics, and the preset-rule check |
| `test_s46/TEST_RESULT.md` | **Single test-set run of the approved model (seed 46)**: accuracy 48.21, macro-F1 45.11, Good Fit recall 36.90 on 1,759 test pairs; plan written before the run in `TEST_PLAN.md` |
| `WEIGHTS.md` | **The weights of all 22 runs** (GitHub release, about 568 MB each), the selected seed, how to load them, and checksums |
| `runs/` | Each run's config, epoch log, validation metrics and class probabilities, and training log |
| `code/c_stage2_deberta_gpu.py` | The training script |
| `code/run_queue.py` | Runs all 22 trainings on the GPUs of one machine |
| `tools/kaggle_upload_weights.py` | The script that moved the weights from Kaggle to the release |

**Rules followed.** Validation split only (1,162 pairs); the test set was never used. The selection rule (beat the baseline on accuracy and Good Fit recall, no drop of more than 2 points in Good Fit precision, macro-F1 or Potential recall) was fixed before the experiments. No CV or job text is stored here.

**To re-run** (one machine with a GPU, e.g. Kaggle T4 x2), next to this repository:
```
git clone -q https://github.com/HIREMINDPROJECT/HireMind-Plan.git && cd HireMind-Plan
git clone -q https://github.com/Hams770/HireMind-DL.git _dl && git -C _dl checkout -q 1f22f34462c400f884bb0a00f061dbea0bd687d5
git clone -q https://github.com/Hams770/Senior-2.git _s2 && git -C _s2 checkout -q ec28dfc85e618a737cb192cbf959714cfee89aa5
cd .. && pip install transformers==4.51.3 huggingface-hub==0.30.2 sentencepiece protobuf
python HireMind-DeBERTa-512/code/run_queue.py out_512
```
