"""Run in Colab with Google Drive mounted: copies the best-epoch weights of all 22 DeBERTa runs from the
GitHub release into MyDrive/HireMind_DeBERTa_512/weights, checking every file's SHA-256."""
import hashlib, json, os, shutil, subprocess, urllib.request
B = "https://github.com/RAWANKHOJAH/HireMind-DeBERTa-512/releases/download/deberta-512-weights-v1/"
D = "/content/drive/MyDrive/HireMind_DeBERTa_512/weights"
os.makedirs(D, exist_ok=True)
m = json.load(urllib.request.urlopen(B + "deberta_512_weights_manifest.json"))
SEL = "M7_deberta_kev_D1_s44_best.pt"
for n in sorted(m, key=lambda n: (n != SEL, n)):
    t = os.path.join(D, n)
    if os.path.exists(t) and os.path.getsize(t) == m[n]["bytes"]:
        print("already there", n, flush=True); continue
    tmp = "/content/" + n
    subprocess.run(["wget", "-q", "-O", tmp, B + n], check=True)
    h = hashlib.sha256()
    with open(tmp, "rb") as f:
        for b in iter(lambda: f.read(1 << 22), b""): h.update(b)
    assert h.hexdigest() == m[n]["sha256"], "checksum mismatch " + n
    shutil.copyfile(tmp, t); os.remove(tmp)
    print("ok", n, flush=True)
json.dump(m, open(os.path.join(D, "deberta_512_weights_manifest.json"), "w"), indent=1)
open(os.path.join(D, "README.txt"), "w").write(
    "Best-epoch weights (PyTorch state_dict) of all 22 DeBERTa-v3-small runs at 512 tokens.\n\n"
    "SELECTED MODEL: M7_deberta_kev_D1_s44_best.pt (Knowledge + evidence, D1, seed 44): the seed closest to the\n"
    "8-seed mean (accuracy 57.23, Good Fit recall 39.45), the same rule used to freeze the BERT-Tiny baseline.\n"
    "Its validation scores: accuracy 57.66, Good Fit recall 49.48, Good Fit precision 50.53, macro-F1 52.64.\n\n"
    "File names: M7_deberta_<k = Knowledge only | kev = Knowledge + evidence>_<D0 | D1 labels>_s<seed>_best.pt\n"
    "Model: DebertaV2ForSequenceClassification from microsoft/deberta-v3-small, 3 labels (0 No Fit, 1 Potential Fit,\n"
    "2 Good Fit), max length 512. Load: model.load_state_dict(torch.load(<file>, map_location='cpu')).\n"
    "SHA-256 of every file: deberta_512_weights_manifest.json. Per-run results and how to load: README.md,\n"
    "deberta_512_all_runs.csv and https://github.com/RAWANKHOJAH/HireMind-DeBERTa-512 (WEIGHTS.md).\n")
print("DONE", len([x for x in os.listdir(D) if x.endswith(".pt")]), "weights in", D, flush=True)
