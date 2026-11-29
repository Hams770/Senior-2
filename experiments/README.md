# HireMind fit classifier: every experiment

This folder keeps every experiment the team ran to improve the fit classifier (FR-09), from the CS4085 Deep Learning
model to the final DeBERTa model, each in its own folder. The platform code that serves the final model is in
`backend/app/fit_model.py`. **All numbers in one place: [RESULTS.md](RESULTS.md).**

**The question.** For a CV and a job description, the classifier suggests No Fit, Potential Fit or Good Fit and HR sees
the evidence. Good Fit was detected poorly. Every experiment tried to raise **Good Fit recall and accuracy together**
without losing Good Fit precision, macro-F1 or Potential Fit recall.

**Rules that hold for every folder.**
- Data: `cnamuangtoun/resume-job-description-fit` at revision 08978e2, frozen split train 4,993 / validation 1,162 /
  test 1,759, job groups disjoint across splits (see the HireMind-DL repository).
- Every choice is made on the validation split. Means over several seeds are compared, never a single lucky seed.
- Selection rule, fixed before the supervisor's plan: a model is better only if its mean beats the current model on
  accuracy **and** Good Fit recall, with no drop of more than 2.0 points in Good Fit precision, macro-F1 or Potential
  Fit recall.
- The test split is run once per finished model, after the choice, and never used to choose.
- No CV or job text is stored here: only IDs, labels, metrics and code. Large weights are linked, with SHA-256.

## The experiments, in order

| Folder | Experiment | Who | What changed | Validation result (mean of seeds) | Outcome |
|---|---|---|---|---|---|
| [01_dl_baseline_m0_256](01_dl_baseline_m0_256) | CS4085 model M0 | team (DL course) | BERT-Tiny, 256 tokens | acc 52.50, GF recall 16.96 (3 seeds) | starting point |
| [02_m0_512_tokens](02_m0_512_tokens) | 256 → 512 tokens | Mervat, Hams | input length | acc 54.33, GF recall 31.72 (3 seeds) | adopted |
| [03_pre_plan_experiments_rawan](03_pre_plan_experiments_rawan) | V3–V8.3 and follow-ups | Rawan | class weights, ordinal loss, evidence order, label down-weighting, cues | single-seed exploratory | not adopted |
| [04_knowledge_v1](04_knowledge_v1) | Knowledge line | Hams | skills-check line before the job text | acc 56.79, GF recall 36.72 (8 seeds) | adopted |
| [05_test_17nov_bert_tiny](05_test_17nov_bert_tiny) | Test of the BERT-Tiny models | Hams | run once on test | see RESULTS.md | reported |
| [06_supervisor_plan_mervat](06_supervisor_plan_mervat) | Dr. Naila's improvement plan A1–E3 | Mervat | labels (D1), evidence selection, models M1–M6, M8 | no setting passed the rule | evidence kept, models not adopted |
| [07_deberta_m7_rawan](07_deberta_m7_rawan) | M7 DeBERTa-v3-small | Rawan | larger encoder with knowledge + evidence, D1 labels | acc 57.23, GF recall 39.45 (8 seeds) | **final model** |

Inside `06_supervisor_plan_mervat`, each model of the plan has its own place:

| Model | What it is | Where |
|---|---|---|
| M1, M2 | TF-IDF + logistic regression / linear SVM | `C_models/C_stage1_*` |
| M3 | XGBoost on structured features | `C_models/C_stage2_m3_m6_validation.csv` |
| M4 | BERT-Tiny + Knowledge v1 (plan E0–E2) | `A1_*`, `A6_*`, `D_experiments/E2_*` |
| M5 | DistilBERT (384 tokens on CPU) | `C_models/C_M5_REPORT.md`, `D_experiments/` |
| M5 at 512 | DistilBERT, every plan step repeated at 512 on GPU | `M5_distilbert_512_followup/` |
| M6 | MiniLM + logistic regression | `C_models/C_stage2_m3_m6_validation.csv` |
| M8 | DistilBERT hybrid (evidence + knowledge + structured features) and ablations | `D_experiments/E5_ABLATION_REPORT.md`, `D_experiments/M8_colab_gpu_seeds43-45.csv` |
| M7 | DeBERTa-v3-small | folder `07_deberta_m7_rawan` |
