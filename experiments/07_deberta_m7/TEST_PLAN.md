# Single test-set evaluation of the approved DeBERTa model (written before the run)

**Model (frozen before this evaluation):** `M7_deberta_kev_D1_s46_best.pt`, DeBERTa-v3-small + Knowledge v1 + B4 evidence selection, trained on D1 labels, seed 46, 512 tokens
(SHA-256 4a3bdaf3696209d8ce82a9ff94e82c1749168f8f5192dacba02150f768c5d512). It was chosen on validation only; the test set was not used for any choice.

**What is run, once:** this one model on the frozen 1,759-pair test split, with exactly the training input pipeline (Knowledge v1 line from the full texts, B4 evidence
selection at 512 tokens, same tokenizer, fp16 inference) - script `code/c_test_deberta_s46.py`.

**Check before the test is read:** the same script first scores the validation split; it must reproduce the recorded validation accuracy (59.12) within 0.3 points,
otherwise it stops without reading the test split.

**Commitments:**
- The test result is reported as obtained, whatever it is. Nothing is retrained, re-tuned, re-run or re-selected after seeing it.
- No other model or seed is run on the test set in this follow-up.
- The result does not change the project's main (frozen) model, BERT-Tiny + Knowledge v1, and is not used to choose between models.
- The earlier team test numbers (about 49% accuracy) are from older BERT-Tiny models without the Knowledge line, so any comparison with them is approximate.
