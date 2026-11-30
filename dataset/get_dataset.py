"""Download the dataset used by the fit classifier and rebuild the frozen train / validation / test split.

    pip install huggingface_hub pandas
    python dataset/get_dataset.py            # writes dataset/raw/{train,validation,test}.csv
    python dataset/get_dataset.py --d1       # also writes dataset/raw/train_D1.csv (reviewed labels)

The CSV files are downloaded from Hugging Face at the pinned revision and checked by SHA-256; every row of the split
is checked against its CV and job IDs, so the result is exactly the data the experiments used. The output files hold
CV and job text and are not committed (dataset/raw/ is git-ignored).
"""
import argparse
import hashlib
import re
import sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
REPO = "cnamuangtoun/resume-job-description-fit"
REVISION = "08978e21714984bb417547d2c0f9b477f5298163"
SHA256 = {"train.csv": "b86fa488a21258015de1750633a9ac410f701ff96bf533f68978dbe3adec6d40",
          "test.csv": "f3c48f4cc3559bf192ebb9c241a30c601b5b8b3eee6f1656dd4d26dfd4b0887a",
          "splits.csv": "2ff3926c70152e6d5f47fbf40acebbb287e3311969618a8c7a20f45861539f9b"}
ROWS = {"train": 4993, "validation": 1162, "test": 1759}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def text_id(text: str) -> str:
    """First 16 hex characters of SHA-256 of the whitespace-normalised, lower-cased text (as in HireMind-DL)."""
    return hashlib.sha256(re.sub(r"\s+", " ", str(text)).strip().lower().encode("utf-8")).hexdigest()[:16]


def download(name: str) -> Path:
    from huggingface_hub import hf_hub_download
    path = Path(hf_hub_download(REPO, name, repo_type="dataset", revision=REVISION))
    if sha256(path) != SHA256[name]:
        sys.exit(f"{name}: SHA-256 does not match the pinned revision")
    return path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--d1", action="store_true", help="also write the training split with the 255 reviewed labels (D1)")
    a = ap.parse_args()
    if sha256(HERE / "splits.csv") != SHA256["splits.csv"]:
        sys.exit("dataset/splits.csv was changed; it must match the frozen split")
    raw = {p: pd.read_csv(download(f"{p}.csv"), keep_default_na=False) for p in ("train", "test")}
    manifest = pd.read_csv(HERE / "splits.csv")
    out = HERE / "raw"
    out.mkdir(exist_ok=True)
    for split, n in ROWS.items():
        rows = manifest[manifest.split == split]
        d = raw[rows.orig_split.iloc[0]].iloc[rows.orig_index.to_numpy()].reset_index(drop=True)
        assert len(d) == n, f"{split}: {len(d)} rows, expected {n}"
        assert d.label.tolist() == rows.label.tolist(), f"{split}: labels differ from the split file"
        assert d.resume_text.map(text_id).tolist() == rows.cv_id.tolist(), f"{split}: CV text does not match"
        assert d.job_description_text.map(text_id).tolist() == rows.job_id.tolist(), f"{split}: job text does not match"
        for k in ("row_uid", "job_group", "label_id"):
            d[k] = rows[k].to_numpy()
        d.to_csv(out / f"{split}.csv", index=False)
        print(f"{split}: {len(d)} pairs, {d.label.value_counts().to_dict()} -> {out / f'{split}.csv'}")
    if a.d1:
        train = pd.read_csv(out / "train.csv", keep_default_na=False)
        changes = pd.read_csv(HERE / "D1_label_changes.csv").set_index("row_uid")
        hit = train.row_uid.isin(changes.index)
        assert hit.sum() == len(changes), "every D1 change must point to a training row"
        assert (train.loc[hit, "label"].to_numpy() == changes.loc[train.row_uid[hit], "old_label"].to_numpy()).all()
        train.loc[hit, "label"] = changes.loc[train.row_uid[hit], "new_label"].to_numpy()
        train.loc[hit, "label_id"] = changes.loc[train.row_uid[hit], "new_label_id"].to_numpy()
        train.to_csv(out / "train_D1.csv", index=False)
        print(f"train_D1: {int(hit.sum())} labels changed -> {out / 'train_D1.csv'}")


if __name__ == "__main__":
    main()
