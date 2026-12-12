# FR-09: the platform's code reproduces each model (1162 validation pairs)

| Model | Accuracy % (recorded) | Macro-F1 % (recorded) | Good Fit recall % (recorded) | Same confusion matrix | CPU ms per pair | Reproduced |
|---|---|---|---|---|---|---|
| M7_deberta_kev_D1_s46 (4a3bdaf3) | 59.04 (59.12) | 53.17 (53.23) | 59.52 (59.52) | False | 501.6 | True |
| M4_bert_tiny_knowledge_s42 (cdd6b385) | 57.40 (57.4) | 50.66 (50.66) | 36.68 (36.68) | True | 15.1 | True |

HR review threshold options for M7_deberta_kev_D1_s46 (validation; configured: 0.35):

| P(Good Fit) ≥ | Sent to HR % | Good Fit caught % | Good Fit among flagged % |
|---|---|---|---|
| 0.2 | 45.1 | 77.2 | 42.6 |
| 0.25 | 40.3 | 73.0 | 45.1 |
| 0.3 | 36.7 | 67.8 | 45.9 |
| 0.35 | 33.5 | 64.0 | 47.6 |
| 0.4 | 29.6 | 57.8 | 48.5 |
| 0.45 | 24.4 | 51.6 | 52.5 |
| 0.5 | 19.7 | 43.6 | 55.0 |

HR review threshold options for M4_bert_tiny_knowledge_s42 (validation; configured: 0.25):

| P(Good Fit) ≥ | Sent to HR % | Good Fit caught % | Good Fit among flagged % |
|---|---|---|---|
| 0.2 | 41.3 | 71.3 | 42.9 |
| 0.25 | 34.7 | 62.3 | 44.7 |
| 0.3 | 29.3 | 54.0 | 45.7 |
| 0.35 | 23.9 | 45.0 | 46.8 |
| 0.4 | 18.6 | 34.6 | 46.3 |
| 0.45 | 14.7 | 27.7 | 46.8 |
| 0.5 | 10.8 | 20.1 | 46.0 |
