# 01 · CS4085 baseline: M0 BERT-Tiny, 256 tokens

The fit classifier of the CS4085 Deep Learning project (repository [Hams770/HireMind-DL](https://github.com/Hams770/HireMind-DL)):
pretrained BERT-Tiny (`google/bert_uncased_L-2_H-128_A-2` @30b0a37c) with a 3-class head, reading the CV and the job
description together (`[CLS] CV [SEP] job [SEP]`), longest-first truncation to 256 tokens. AdamW, learning rate 1e-4,
batch 16, 3 epochs. Code, data preparation, splits and the paper's results are in that repository.

| Split | Seeds | Accuracy | Macro-F1 | Good Fit recall | Good Fit precision |
|---|---|---|---|---|---|
| Validation | 42 | 55.59 | 46.54 | 23.88 | 46.62 |
| Validation | mean of 42–44 | 52.50 | 40.01 | 16.96 | 32.78 |
| Test (run once) | 42 | 46.33 | 37.89 | 15.07 | 19.94 |

Main problem: the median CV–job pair is about 1,563 tokens, so 256 tokens show the model about a sixth of the text,
and Good Fit is rarely found. The seed-42 weights (`backend/models/M0_s42_lr0.0001.pt`, SHA-256 6ac7862e…) were the platform's first
FR-09 model until 29 Nov 2026. They stay in `backend/models/` for reference; the platform no longer serves them. Validation numbers: `../02_m0_512_tokens/compare_256_512.md`; test numbers: `../05_test_17nov_bert_tiny/final_test.md`.
