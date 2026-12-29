"""Offline checks for the published V8.4 kit and V8.1A policy selection."""
import csv
import json
from pathlib import Path
from zipfile import ZipFile
import numpy as np

root = Path(__file__).resolve().parents[1]
v8 = root / "marc/v8"
wild = v8 / "lab/wild"
fit = v8 / "V8.4"
kit = fit / "Office00"

def check(condition, reason):
    if not condition:
        raise ValueError(reason)

with ZipFile(root / "office/Plate00.zip") as archive:
    files = {str(p.relative_to(fit)): p for p in kit.rglob("*") if p.is_file() and not p.name.startswith(".")}
    check(set(files) == {n for n in archive.namelist() if not n.endswith("/")}, "Kit inventory changed")
    for name, p in files.items():
        check(p.read_bytes() == archive.read(name), f"Repack {name}")

with (fit / "PlateManifest.csv").open() as f:
    rows = list(csv.DictReader(f))
check(len(rows) == 23 and sum(int(r["Count"]) for r in rows) == 78, "Review plate counts")
check(len(list((fit/"STL").glob("*.stl"))) == 78, "Missing STL")
for row in rows:
    with ZipFile(fit / row["File"]) as z:
        check(z.testzip() is None, row["File"])
plate = fit / rows[0]["File"]
check((kit / plate.name).read_bytes() == plate.read_bytes(), "Plate 00 differs from main plates")
print("23 plates, 78 STLs, office ZIP matches Office00")

clips = json.loads((wild/"clips.json").read_text())
sample = json.loads((wild/"personality/policies.json").read_text())
studio = (wild/"personality/Marc-Personality.html").read_text()
policies, _ = json.JSONDecoder().raw_decode(studio.split("const bank=", 1)[1])
check(all(policies[k] == v for k, v in sample.items()) and len(sample) == 6, "Parity sample mismatch")
with np.load(wild/"bank.npz") as bank, np.load(wild/"eval.npz") as data:
    weights = bank["p"]
    a, b = data["a"], data["b"]
    passed = set(np.flatnonzero((a[:, -1] > 0) & (b[:, -1] > 0)))
    ids = [c["id"] for c in clips]
    check(len(weights) == len(a) == len(b) == 641, "Search archive size changed")
    check(len(ids) == 198 and set(ids) == passed == set(map(int, policies)), "Selection mismatch")
    check(ids[:6] == [568,529,633,538,599,52], "Featured moves changed")
    for i in ids:
        np.testing.assert_allclose(weights[i], policies[str(i)], rtol=1e-6)
print("641 policies, 198 dual-surface passes, all selected weights match")
