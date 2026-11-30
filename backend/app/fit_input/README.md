# Fit classifier input pipeline (frozen)

The final model (DeBERTa-v3-small, `experiments/07_deberta_m7`) was trained on inputs built by these modules, so
the platform builds its inputs with the **same files** (only a credit line in the comment of
`structured_extractor.py` was removed; no code changed). They are copied from
HIREMINDPROJECT/HireMind-Plan, `code/e2-evidence/e2/` at commit 7a6bc28 (plan steps B1 and B4):

| File | What it does | SHA-256 (first 16) |
|---|---|---|
| `skills_vocab_senior2_ORIGINAL.py` | the platform's skill vocabulary at the time of training (identical to `app/skills.py` today) | 37b3ab8a2a59d19b |
| `knowledge_v1_ORIGINAL.py` | Knowledge v1 line: required skills found / missing, years | c8e4021139d4bc1a |
| `structured_extractor.py` | B1 extractor v3.1: requirements and CV claims with character offsets | d0d0a3d0c4984bc7 |
| `matcher.py` | sentence units of a text (`units`); the semantic matcher in it is not used | 881e5834319f37f9 |
| `b4_select.py` | B4 evidence selection: keeps the sentences with requirements and evidence within 512 tokens | a7cf7f683bb6689e |

If `app/skills.py` changes later, these copies keep the model's inputs as they were in training.
