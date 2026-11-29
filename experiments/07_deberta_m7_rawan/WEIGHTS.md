# DeBERTa weights

The best-epoch weights of all 22 DeBERTa-v3-small runs at 512 tokens are attached to the GitHub release [deberta-512-weights-v1](https://github.com/RAWANKHOJAH/HireMind-DeBERTa-512/releases/tag/deberta-512-weights-v1) (each about 568 MB, too large for the repository itself).

**Approved model: `M7_deberta_kev_D1_s46_best.pt`** (Knowledge + evidence on D1, seed 46): accuracy 59.12, Good Fit recall 59.52 (the highest of all 22 runs), Good Fit precision 48.31, macro-F1 53.23, Potential recall 27.89; it passes the selection rule on its own. As a single seed chosen on validation, its scores are above the configuration's 8-seed mean (accuracy 57.23, Good Fit recall 39.45), which remains the expected level of the configuration. Seed 44 is the seed closest to that mean (distance with each metric divided by its standard deviation across the 8 seeds: 0.72, next closest seed 48 at 0.78).

**Format.** Each file is a PyTorch `state_dict` for `DebertaV2ForSequenceClassification` built from `microsoft/deberta-v3-small` with 3 labels (0 No Fit, 1 Potential Fit, 2 Good Fit), max length 512. Load with:

```python
import torch
from transformers import AutoModelForSequenceClassification, AutoTokenizer
tok = AutoTokenizer.from_pretrained("microsoft/deberta-v3-small")
model = AutoModelForSequenceClassification.from_pretrained("microsoft/deberta-v3-small", num_labels=3)
model.load_state_dict(torch.load("M7_deberta_kev_D1_s46_best.pt", map_location="cpu"))
model.eval()
```

The input must be built as in training: the Knowledge v1 line and, for E2, B4 evidence selection (see `code/c_stage2_deberta_gpu.py`).

**Checksums.** Full SHA-256 values are in `runs/deberta_512_weights_manifest.json` (also attached to the release) and match GitHub's own digest of every file.

**Per-run files** in `runs/<run>/`: `C_stage2_M7_config.json` (settings), `C_stage2_M7_epoch_log.csv` (validation metrics per epoch), `C_stage2_m7_validation.csv` (final metrics and confusion matrix), `C_stage2_M7_validation_predictions.csv` (predicted class and class probabilities per validation pair, IDs only) and `full_log.txt` (training log). The same files are in `deberta_512_run_files.zip` on the release. No CV or job text is included.

| Configuration | Seed | Accuracy | Good Fit recall | Best epoch | Weights | SHA-256 |
|---|---|---|---|---|---|---|
| Knowledge + evidence (E2), D1 | 42 | 55.08 | 29.07 | 5 | [M7_deberta_kev_D1_s42_best.pt](https://github.com/RAWANKHOJAH/HireMind-DeBERTa-512/releases/download/deberta-512-weights-v1/M7_deberta_kev_D1_s42_best.pt) | `ad6b63b0bcf2571a…` |
| Knowledge + evidence (E2), D1 | 43 | 59.55 | 39.45 | 5 | [M7_deberta_kev_D1_s43_best.pt](https://github.com/RAWANKHOJAH/HireMind-DeBERTa-512/releases/download/deberta-512-weights-v1/M7_deberta_kev_D1_s43_best.pt) | `26926999090ded02…` |
| Knowledge + evidence (E2), D1 | 44 (closest to mean) | 57.66 | 49.48 | 5 | [M7_deberta_kev_D1_s44_best.pt](https://github.com/RAWANKHOJAH/HireMind-DeBERTa-512/releases/download/deberta-512-weights-v1/M7_deberta_kev_D1_s44_best.pt) | `2a45a75271466eac…` |
| Knowledge + evidence (E2), D1 | 45 | 56.28 | 21.45 | 5 | [M7_deberta_kev_D1_s45_best.pt](https://github.com/RAWANKHOJAH/HireMind-DeBERTa-512/releases/download/deberta-512-weights-v1/M7_deberta_kev_D1_s45_best.pt) | `a6f82051e215f729…` |
| Knowledge + evidence (E2), D1 | 46 **(approved)** | 59.12 | 59.52 | 3 | [M7_deberta_kev_D1_s46_best.pt](https://github.com/RAWANKHOJAH/HireMind-DeBERTa-512/releases/download/deberta-512-weights-v1/M7_deberta_kev_D1_s46_best.pt) | `4a3bdaf3696209d8…` |
| Knowledge + evidence (E2), D1 | 47 | 59.72 | 56.75 | 5 | [M7_deberta_kev_D1_s47_best.pt](https://github.com/RAWANKHOJAH/HireMind-DeBERTa-512/releases/download/deberta-512-weights-v1/M7_deberta_kev_D1_s47_best.pt) | `18e4918f40adb4f5…` |
| Knowledge + evidence (E2), D1 | 48 | 55.68 | 36.68 | 5 | [M7_deberta_kev_D1_s48_best.pt](https://github.com/RAWANKHOJAH/HireMind-DeBERTa-512/releases/download/deberta-512-weights-v1/M7_deberta_kev_D1_s48_best.pt) | `f23dc7ae16f2af81…` |
| Knowledge + evidence (E2), D1 | 49 | 54.73 | 23.18 | 3 | [M7_deberta_kev_D1_s49_best.pt](https://github.com/RAWANKHOJAH/HireMind-DeBERTa-512/releases/download/deberta-512-weights-v1/M7_deberta_kev_D1_s49_best.pt) | `9f9633fcc46fe21e…` |
| Knowledge + evidence (E2), D0 | 42 | 52.41 | 29.07 | 5 | [M7_deberta_kev_D0_s42_best.pt](https://github.com/RAWANKHOJAH/HireMind-DeBERTa-512/releases/download/deberta-512-weights-v1/M7_deberta_kev_D0_s42_best.pt) | `2b85a8524bc5233f…` |
| Knowledge + evidence (E2), D0 | 43 | 54.99 | 36.68 | 4 | [M7_deberta_kev_D0_s43_best.pt](https://github.com/RAWANKHOJAH/HireMind-DeBERTa-512/releases/download/deberta-512-weights-v1/M7_deberta_kev_D0_s43_best.pt) | `63bbfe323bd3257c…` |
| Knowledge + evidence (E2), D0 | 44 | 58.43 | 50.52 | 5 | [M7_deberta_kev_D0_s44_best.pt](https://github.com/RAWANKHOJAH/HireMind-DeBERTa-512/releases/download/deberta-512-weights-v1/M7_deberta_kev_D0_s44_best.pt) | `5ded491207c55847…` |
| Knowledge + evidence (E2), D0 | 45 | 55.34 | 26.64 | 5 | [M7_deberta_kev_D0_s45_best.pt](https://github.com/RAWANKHOJAH/HireMind-DeBERTa-512/releases/download/deberta-512-weights-v1/M7_deberta_kev_D0_s45_best.pt) | `72e4b269646f7166…` |
| Knowledge + evidence (E2), D0 | 46 | 58.86 | 58.48 | 5 | [M7_deberta_kev_D0_s46_best.pt](https://github.com/RAWANKHOJAH/HireMind-DeBERTa-512/releases/download/deberta-512-weights-v1/M7_deberta_kev_D0_s46_best.pt) | `9b11fcf861d527e6…` |
| Knowledge + evidence (E2), D0 | 47 | 57.57 | 49.83 | 5 | [M7_deberta_kev_D0_s47_best.pt](https://github.com/RAWANKHOJAH/HireMind-DeBERTa-512/releases/download/deberta-512-weights-v1/M7_deberta_kev_D0_s47_best.pt) | `1ce46bd6fffc1235…` |
| Knowledge + evidence (E2), D0 | 48 | 57.66 | 34.95 | 4 | [M7_deberta_kev_D0_s48_best.pt](https://github.com/RAWANKHOJAH/HireMind-DeBERTa-512/releases/download/deberta-512-weights-v1/M7_deberta_kev_D0_s48_best.pt) | `7a27f27792a1cfe2…` |
| Knowledge + evidence (E2), D0 | 49 | 47.76 | 38.75 | 4 | [M7_deberta_kev_D0_s49_best.pt](https://github.com/RAWANKHOJAH/HireMind-DeBERTa-512/releases/download/deberta-512-weights-v1/M7_deberta_kev_D0_s49_best.pt) | `541bb3d2f22b78a2…` |
| Knowledge only (E1), D1 | 42 | 53.87 | 44.64 | 3 | [M7_deberta_k_D1_s42_best.pt](https://github.com/RAWANKHOJAH/HireMind-DeBERTa-512/releases/download/deberta-512-weights-v1/M7_deberta_k_D1_s42_best.pt) | `50b8bfb92c64754b…` |
| Knowledge only (E1), D1 | 43 | 58.69 | 38.75 | 5 | [M7_deberta_k_D1_s43_best.pt](https://github.com/RAWANKHOJAH/HireMind-DeBERTa-512/releases/download/deberta-512-weights-v1/M7_deberta_k_D1_s43_best.pt) | `da6c905d7ae59c58…` |
| Knowledge only (E1), D1 | 44 | 54.82 | 34.26 | 4 | [M7_deberta_k_D1_s44_best.pt](https://github.com/RAWANKHOJAH/HireMind-DeBERTa-512/releases/download/deberta-512-weights-v1/M7_deberta_k_D1_s44_best.pt) | `7f9b2e4eabd6e476…` |
| Knowledge only (E0), D0 | 42 | 51.98 | 43.94 | 4 | [M7_deberta_k_D0_s42_best.pt](https://github.com/RAWANKHOJAH/HireMind-DeBERTa-512/releases/download/deberta-512-weights-v1/M7_deberta_k_D0_s42_best.pt) | `5b07a327669c001d…` |
| Knowledge only (E0), D0 | 43 | 53.87 | 17.30 | 5 | [M7_deberta_k_D0_s43_best.pt](https://github.com/RAWANKHOJAH/HireMind-DeBERTa-512/releases/download/deberta-512-weights-v1/M7_deberta_k_D0_s43_best.pt) | `2efb6d4e33aa54cf…` |
| Knowledge only (E0), D0 | 44 | 54.82 | 26.99 | 5 | [M7_deberta_k_D0_s44_best.pt](https://github.com/RAWANKHOJAH/HireMind-DeBERTa-512/releases/download/deberta-512-weights-v1/M7_deberta_k_D0_s44_best.pt) | `967ecfc5fe117a47…` |
