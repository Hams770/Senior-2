"""Score the approved DeBERTa model (kev_D1 seed 46) once: validation first (must reproduce the recorded 59.12 accuracy within 0.3), then the test split.
Inputs are built exactly as in training (c_stage2_deberta_gpu.py): Knowledge v1 line from the full texts + B4 evidence selection, 512 tokens.
usage: python c_test_deberta_s46.py <HireMind-DL checkout (_dl)> <E2 module dir> <weights .pt> <out dir>   (see TEST_PLAN.md)"""
import hashlib, json, sys, time
from pathlib import Path
import numpy as np, pandas as pd, torch
root, e2dir, wpath, out = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3]), Path(sys.argv[4]); out.mkdir(parents=True, exist_ok=True)
SHA = "4a3bdaf3696209d8ce82a9ff94e82c1749168f8f5192dacba02150f768c5d512"
h = hashlib.sha256()
with open(wpath, "rb") as f:
    for b in iter(lambda: f.read(1 << 22), b""): h.update(b)
assert h.hexdigest() == SHA, "weights checksum mismatch"
sys.path.insert(0, str(root / "src")); sys.path.insert(0, e2dir)
from hiremind_dl import load_config
from hiremind_dl.data import download_raw, load_manifest, read_raw, split_frame
from transformers import AutoModelForSequenceClassification, AutoTokenizer
import b4_select
from b4_select import select_pair, assemble
from knowledge_v1_ORIGINAL import features as kfeat, knowledge_line as kline_of
from structured_extractor import structure_pair
MODEL, L = "microsoft/deberta-v3-small", 512
b4_select.MAXLEN = L
cfg = load_config(); man = load_manifest(cfg)
tok = AutoTokenizer.from_pretrained(MODEL)
model = AutoModelForSequenceClassification.from_pretrained(MODEL, num_labels=3)
model.load_state_dict(torch.load(wpath, map_location="cpu")); model.eval()
DEV = "cuda" if torch.cuda.is_available() else "cpu"; AMP = DEV == "cuda"; model.to(DEV)

def build(d):
    cvs, jds, over = [], [], 0
    for r in d.itertuples():
        cv = r.resume_text if isinstance(r.resume_text, str) else ""
        jd = r.job_description_text if isinstance(r.job_description_text, str) else ""
        kl = kline_of(kfeat(cv, jd)) + "\n"
        sel = select_pair(cv, jd, tok, structure_pair(r.row_uid, cv, jd), None, reserve=len(tok(kl, add_special_tokens=False)["input_ids"]))
        tcv, tjd = assemble(cv, jd, sel)
        if len(tok(tcv, kl + tjd)["input_ids"]) > L: over += 1
        cvs.append(tcv); jds.append(kl + tjd)
    e = tok(cvs, jds, truncation="longest_first", max_length=L, padding="max_length", return_tensors="pt")
    return e["input_ids"], e["attention_mask"], over

def predict(ii, mm):
    P = []
    with torch.no_grad():
        for o in range(0, len(ii), 32):
            with torch.autocast("cuda", dtype=torch.float16, enabled=AMP):
                lg = model(input_ids=ii[o:o + 32].to(DEV), attention_mask=mm[o:o + 32].to(DEV)).logits
            P.append(lg.float().softmax(-1).cpu())
    P = torch.cat(P).numpy(); return P.argmax(1), P

def metrics(y, p):
    cm = np.zeros((3, 3), int)
    for a, b in zip(y, p): cm[a, b] += 1
    tp = np.diag(cm).astype(float)
    pr = np.divide(tp, cm.sum(0), out=np.zeros(3), where=cm.sum(0) > 0); rc = np.divide(tp, cm.sum(1), out=np.zeros(3), where=cm.sum(1) > 0)
    f = np.divide(2 * pr * rc, pr + rc, out=np.zeros(3), where=(pr + rc) > 0)
    m = {"accuracy_pct": 100 * tp.sum() / cm.sum(), "macro_f1_pct": 100 * f.mean()}
    for i, c in enumerate(["no_fit", "potential_fit", "good_fit"]):
        m[f"{c}_precision_pct"], m[f"{c}_recall_pct"], m[f"{c}_f1_pct"] = 100 * pr[i], 100 * rc[i], 100 * f[i]
    return m, cm

def save(name, d, p, P, m, cm, over):
    pd.DataFrame({"row_uid": d.row_uid, "true_id": d.label_id, "pred_id": p, "p_no": P[:, 0], "p_potential": P[:, 1], "p_good": P[:, 2]}).to_csv(out / f"{name}_predictions.csv", index=False)
    pd.DataFrame([dict(model="M7_deberta_kev_D1_s46", split=name, rows=len(d), class_counts=json.dumps(np.bincount(d.label_id, minlength=3).tolist()), pairs_over_budget=over,
                       **{k: round(v, 4) for k, v in m.items()}, confusion_true_rows_pred_cols=json.dumps(cm.tolist(), separators=(",", ":")))]).to_csv(out / f"{name}_result.csv", index=False)
    print(name.upper(), {k: round(v, 2) for k, v in m.items()}, "confusion", cm.tolist(), flush=True)

raw = {"train": read_raw(download_raw(cfg, "train"))}
va = split_frame(raw, man, "validation", 1162)
vi, vm, vo = build(va); p, P = predict(vi, vm); m, cm = metrics(va.label_id.to_numpy(), p); save("validation", va, p, P, m, cm, vo)
if abs(m["accuracy_pct"] - 59.1222) > 0.3:
    sys.exit(f"STOP: validation accuracy {m['accuracy_pct']:.2f} does not reproduce 59.12; the test split was NOT read")
print("validation reproduced; reading the test split once", flush=True)
raw["test"] = read_raw(download_raw(cfg, "test"))
te = split_frame(raw, man, "test", 1759)
ti, tm, to = build(te); p, P = predict(ti, tm); m, cm = metrics(te.label_id.to_numpy(), p); save("test", te, p, P, m, cm, to)
json.dump(dict(model=MODEL, weights=wpath.name, weights_sha256=SHA, max_len=L, input="Knowledge v1 + B4 evidence selection, as in training", fp16=AMP,
               device=torch.cuda.get_device_name(0) if AMP else "cpu", torch=torch.__version__, utc=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
               note="single run, see TEST_PLAN.md"), open(out / "test_run_config.json", "w"), indent=1)
print("TEST DONE", flush=True)
