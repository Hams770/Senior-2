# Fit classifier weights

| File | Model | Used by the platform |
|---|---|---|
| `M7_deberta_kev_D1_s46_best.pt` (568 MB, not in git) | DeBERTa-v3-small + knowledge + evidence, final model | yes, first choice; download with `python -m app.cli fetch-model` |
| `M4_bert_tiny_knowledge_s42.pt` | BERT-Tiny + Knowledge v1, 512 tokens | yes, fallback when the DeBERTa file is missing |
| `M0_s42_lr0.0001.pt` | CS4085 model M0, BERT-Tiny, 256 tokens | no, kept for reference (`experiments/01_dl_baseline_m0_256`) |

`fit_model.json` lists the served models with their SHA-256, input, review threshold and recorded results.
