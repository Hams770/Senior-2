# 05 · Test of the BERT-Tiny models (17 Nov 2026, run once)

After every choice was fixed on validation, `final.workflow.yml` trained the knowledge model (seed 42) in GitHub
Actions, checked that it reproduced its recorded validation result (57.40 / 50.66 / 36.68), and then ran the test
split once for three models (`final_test.py`). Nothing was changed after the test.

| Model (seed 42) | Accuracy | Macro-F1 | GF recall | GF precision | HR review flag | Sent to HR | GF reaching HR |
|---|---|---|---|---|---|---|---|
| M0, 256 tokens (CS4085) | 46.33 | 37.89 | 15.07 | 19.94 | P(GF) ≥ 0.225 | 38.0% | 35.4% |
| M0, 512 tokens | 48.04 | 41.33 | 34.28 | 32.91 | P(GF) ≥ 0.25 | 46.0% | 62.2% |
| BERT-Tiny + Knowledge v1, 512 | 49.29 | 43.21 | 39.08 | 35.24 | P(GF) ≥ 0.25 | 39.4% | 52.4% |

Confusion matrices and all columns: `final_test.md` / `final_test.json`. The knowledge model's weights
(17.6 MB, SHA-256 `cdd6b385…ada4d8b`, see `info.json`) are in `backend/models/M4_bert_tiny_knowledge_s42.pt`: the platform's fallback model.
The final model (DeBERTa) was tested later, once: folder 07.
