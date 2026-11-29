# 06 · Dr. Naila's improvement plan (A1–E3), carried out by Mervat

The supervisor's plan (19 Nov 2026) asked which factor explains the weak Good Fit detection (labels, evidence
representation or classifier), changing one factor at a time on fixed splits, with means over seeds and the test split
left untouched. This folder is Mervat's complete work, copied from HIREMINDPROJECT/HireMind-Plan without changes
(except: notebook outputs cleared, raw run archives and weights left out). **Start with `FINAL_REPORT.md`**;
`00_overview/FINAL_RESULTS_REPORT.md` is the source of every number and `00_overview/PLAN_COMPLIANCE_CHECKLIST_v4.md`
maps each plan item to its files.

| Phase | Folder | What | Result |
|---|---|---|---|
| A1 | `A1_baseline_reproduction` | re-run of M4 (BERT-Tiny + Knowledge v1), 8 seeds | 7 of 8 seeds identical |
| A2 | `A2_data_quality` | data quality on the training split | 99.6% of pairs exceed 512 tokens; 551 of 636 CVs also in other splits |
| A3 | `A3_label_rubric` | labelling guidelines v2, 12 worked examples, pilot | pilot κ 0.714 |
| A4 | `A4_review` | 400 training pairs, two independent reviewers, adjudication | agreement 65.5%, κ 0.365; 255 confirmed label errors |
| A5 | `A5_label_overlay_D1` | D1 = original labels + 255 changes, training only (IDs only) | used by later experiments |
| A6 | `A6_D0_vs_D1` | M4 on D0 vs D1, 8 seeds | GF recall −11.8, GF precision +5.0, Potential +5.4 |
| B1 | `B1_structured_schema` | requirements and CV claims with source pointers | all 4,993 training pairs |
| B2 | `B2_extraction_benchmark` | 30 hand-annotated pairs | skill precision 0.51, recall 0.38 |
| B3 | `B3_matcher` | exact + sentence-similarity matching | AUC 0.58: similarity is not proof |
| B4 | `B4_truncation` | keep the sentences with requirements and evidence | evidence kept 33% → 80%, requirements 34% → 90% |
| C | `C_models` | M1, M2, M3, M5, M6 and the preset selection rule | none beats M4 |
| D | `D_experiments`, `D_error_analysis` | E0–E5 controlled experiments, robustness, ablations (M8), every run per seed | evidence is the strongest factor; no setting passes the rule |
| M5 at 512 | `M5_distilbert_512_followup` | DistilBERT plan steps repeated at 512 tokens on GPU (22 trainings) | closest: knowledge + evidence on D1, 56.26 / 35.99, does not pass |
| E1 | `E1_frozen_model` | model card of the plan's frozen BERT-Tiny model (seed 46) | |
| E2 | `E2_HR_prototype` | advice-only HR review prototype, 10 documented validation cases | |
| E3 | `E3_testing` | browser tests, five HR participants, platform tests | 33/33 prototype tests |

`code/` holds the code of every step; `code/platform-m4/` is the patch that served the plan's frozen BERT-Tiny model in
the platform. The weights of the 8 BERT-Tiny seeds are in HIREMINDPROJECT/HireMind-Plan (`weights/`, with SHA-256).
After this plan the supervisor adopted DeBERTa (folder 07), the plan's optional M7.
