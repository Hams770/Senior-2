"""Run inside a Kaggle notebook that has the two DeBERTa run outputs attached as input.
Uploads every DeBERTa run's best-epoch weights (*_best.pt) as assets of the GitHub release
'deberta-512-weights-v1' of this repository, plus one zip with each run's small files
(config, epoch log, validation metrics and class probabilities, training log) and a manifest
with SHA-256 checksums. Sign-in uses GitHub's device flow: the account owner opens
github.com/login/device and enters the code shown; the token stays in this process only."""
import hashlib, json, os, sys, time, zipfile
from pathlib import Path
import requests

REPO = "RAWANKHOJAH/HireMind-DeBERTa-512"
TAG = "deberta-512-weights-v1"
CLIENT_ID = "178c6fc778ccc68e1d6a"  # GitHub CLI's public OAuth app

def p(*a): print(*a, flush=True)

runs = {}
for root, dirs, files in os.walk("/kaggle/input"):
    name = Path(root).name
    if name.startswith("M7_deberta_") and any(f.endswith("_best.pt") for f in files):
        runs.setdefault(name, Path(root))
p(len(runs), "DeBERTa runs found:", ", ".join(sorted(runs)))
if len(runs) != 22:
    p("WARNING: expected 22 runs")

# device flow sign-in
r = requests.post("https://github.com/login/device/code", data={"client_id": CLIENT_ID, "scope": "public_repo"}, headers={"Accept": "application/json"}).json()
p("\n==============================")
p("Open:", r["verification_uri"], " and enter the code:", r["user_code"])
p("==============================\n")
tok, wait = None, r.get("interval", 5)
t0 = time.time()
while tok is None and time.time() - t0 < r.get("expires_in", 900):
    time.sleep(wait)
    a = requests.post("https://github.com/login/oauth/access_token", data={"client_id": CLIENT_ID, "device_code": r["device_code"], "grant_type": "urn:ietf:params:oauth:grant-type:device_code"}, headers={"Accept": "application/json"}).json()
    if "access_token" in a: tok = a["access_token"]
    elif a.get("error") == "slow_down": wait += 5
    elif a.get("error") not in ("authorization_pending",): sys.exit("sign-in failed: " + a.get("error", "?"))
if tok is None: sys.exit("code expired; run the cell again")
p("signed in")
H = {"Authorization": "Bearer " + tok, "Accept": "application/vnd.github+json"}
API = "https://api.github.com/repos/" + REPO

rel = requests.get(f"{API}/releases/tags/{TAG}", headers=H)
if rel.status_code == 404:
    body = ("Best-epoch weights (state_dict, PyTorch) of all 22 DeBERTa-v3-small runs at 512 tokens: "
            "Knowledge + evidence (E2) on D0 and D1, seeds 42-49; Knowledge only (E0 on D0, E1 on D1), seeds 42-44. "
            "Selected candidate: M7_deberta_kev_D1_s44 (the seed closest to the 8-seed mean of Knowledge + evidence on D1). "
            "SHA-256 checksums are in deberta_512_weights_manifest.json; each run's config, epoch log and validation outputs are in deberta_512_run_files.zip.")
    rel = requests.post(f"{API}/releases", headers=H, json={"tag_name": TAG, "target_commitish": "main", "name": "DeBERTa-v3-small 512: weights of all 22 runs", "body": body})
rel.raise_for_status(); rel = rel.json()
have = {a["name"]: a for a in rel.get("assets", [])}
up = rel["upload_url"].split("{")[0]

def upload(path, name, ctype="application/octet-stream"):
    size = path.stat().st_size
    if name in have and have[name]["size"] == size and have[name]["state"] == "uploaded":
        p("already there:", name); return
    if name in have:
        requests.delete(f"{API}/releases/assets/{have[name]['id']}", headers=H)
    for attempt in range(4):
        try:
            with open(path, "rb") as f:
                q = requests.post(up, params={"name": name}, data=f, headers={**H, "Content-Type": ctype, "Content-Length": str(size)}, timeout=3600)
            if q.status_code in (200, 201):
                p(f"uploaded {name} ({size/1e6:.1f} MB)"); return
            p("upload failed", name, q.status_code, q.text[:200])
            for a in requests.get(f"{API}/releases/{rel['id']}/assets?per_page=100", headers=H).json():
                if a["name"] == name: requests.delete(f"{API}/releases/assets/{a['id']}", headers=H)
        except Exception as e:
            p("upload error", name, e)
        time.sleep(10)
    sys.exit("could not upload " + name)

manifest, zpath = {}, Path("/kaggle/working/deberta_512_run_files.zip")
with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
    for name in sorted(runs):
        d = runs[name]
        for f in sorted(d.iterdir()):
            if f.is_file() and not f.name.endswith(".pt"):
                z.write(f, f"{name}/{f.name}")
for name in sorted(runs):
    w = [f for f in runs[name].iterdir() if f.name.endswith("_best.pt")][0]
    h = hashlib.sha256()
    with open(w, "rb") as f:
        for b in iter(lambda: f.read(1 << 22), b""): h.update(b)
    asset = f"{name}_best.pt"
    manifest[asset] = {"run": name, "original_file": w.name, "bytes": w.stat().st_size, "sha256": h.hexdigest()}
    upload(w, asset)
mp = Path("/kaggle/working/deberta_512_weights_manifest.json"); mp.write_text(json.dumps(manifest, indent=1))
upload(mp, mp.name, "application/json")
upload(zpath, zpath.name, "application/zip")
p("\nDONE:", len(manifest), "weights uploaded ->", rel["html_url"])
