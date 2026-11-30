# 02 · 256 → 512 tokens

Same model and settings as folder 01; only the input length changes from 256 to 512 tokens (the Senior II midterm
commitment). Seeds 42–44 were trained at 512 (and one class-weighted run, weight 1.5 on Good Fit) on Colab; the
check here (`compare_256_512.py`, run in GitHub Actions by `eval-512.workflow.yml`) reloads every weight file, verifies
its SHA-256, reproduces the recorded confusion matrices, and compares 256 and 512 on validation only.

| Length | Seeds | Accuracy | Macro-F1 | Good Fit recall | Good Fit precision |
|---|---|---|---|---|---|
| 256 | 42–44 | 52.50 | 40.01 | 16.96 | 32.78 |
| 512 | 42–44 | 54.33 | 45.36 | 31.72 | 37.18 |
| 512, class weight 1.5 | 42 | 57.92 | 50.34 | 32.18 | 56.02 |

**Outcome:** 512 tokens adopted for every later experiment. The class-weighted run raised accuracy but not Good Fit
recall against 512 seed 42 (43.60), so it was not adopted. Full table, CPU latency and HR review-flag options:
`compare_256_512.md`.

`weights/` holds every weight file of this comparison (256: seeds 43 and 44; 512: seeds 42–44 and the class-weighted
run), 17.6 MB each; their SHA-256 values are checked in `compare_256_512.py`. The 256 seed-42 file is `backend/models/M0_s42_lr0.0001.pt`. Test of the 512 model: folder 05.
