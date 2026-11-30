# 🗃️ Dataset

| | |
|---|---|
| **Name** | resume-job-description-fit |
| **Source** | Hugging Face: [cnamuangtoun/resume-job-description-fit](https://huggingface.co/datasets/cnamuangtoun/resume-job-description-fit) |
| **Pinned revision** | `08978e21714984bb417547d2c0f9b477f5298163` (files checked by SHA-256) |
| **Columns** | `resume_text`, `job_description_text`, `label` |
| **Labels** | No Fit, Potential Fit, Good Fit |
| **Raw size** | 8,000 CV–job pairs (6,241 train / 1,759 test); 643 unique CVs, 351 unique jobs |
| **Use** | Approved by the course instructor for this project |

## ⬇️ How to get it

```sh
pip install huggingface_hub pandas
python dataset/get_dataset.py          # dataset/raw/train.csv, validation.csv, test.csv
python dataset/get_dataset.py --d1     # also dataset/raw/train_D1.csv, with the 255 reviewed training labels
```

The script downloads the two files at the pinned revision, checks their SHA-256, rebuilds the frozen split and checks
every row against its CV and job IDs, so you get exactly the data every experiment used. The files are written to
`dataset/raw/`, which is not committed.

## ✂️ The frozen split (in this folder)

| Split | Pairs | No Fit | Potential Fit | Good Fit | Job groups |
|---|---|---|---|---|---|
| Train | 4,993 | 2,533 | 1,231 | 1,229 | 223 |
| Validation | 1,162 | 579 | 294 | 289 | 55 |
| Test | 1,759 | 857 | 444 | 458 | 71 |

- `splits.csv`: one row per pair with its split, `cv_id`, `job_id`, `job_group` and label. **IDs only, no CV or job
  text.** `cv_id` / `job_id` are the first 16 hex characters of SHA-256 of the whitespace-normalised, lower-cased text.
- `manifest.json`: the cleaning policy, removals and overlap checks.
- `D1_label_changes.csv`: the 255 training labels corrected after the two-reviewer review (IDs and labels only); used by
  the final DeBERTa model. Validation and test labels were never changed.

**Cleaning and split policy** (fixed before any training, seed 42): every row of a pair that carries conflicting labels
was removed (6 pairs, 12 rows); one copy of exact duplicates was kept; training rows whose job is a near-duplicate of a
test job (TF-IDF cosine ≥ 0.95) were dropped (73 rows); the official test file is the test set; validation is one fold
of `StratifiedGroupKFold(5, shuffle=True, random_state=42)` grouped by job. No job appears in two splits; the same CV can
appear with different jobs. The split was built in the CS4085 project
([HireMind-DL/splits](https://github.com/Hams770/HireMind-DL/tree/main/splits)), and this folder holds an identical copy.

## ⚠️ Limitations

- The dataset has no dataset card or licence, and the origin of the CVs and of the labels is not documented. For that
  reason the CV and job text is not stored in this repository.
- English text, mainly US job postings.
- Many CVs appear in both training and test (with other jobs), so the test measures unseen jobs with possibly familiar
  CVs, not unseen candidates.
