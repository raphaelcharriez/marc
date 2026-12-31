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

# V10 supersedes the archived full-build queues.
from xml.etree import ElementTree as ET
import io,re
v10=root/'marc/v10'
with ZipFile(root/'office/Marc-Office.zip') as z:
    check(z.testzip() is None,'Office ZIP CRC')
    check(sorted(n for n in z.namelist() if n.startswith('Phase1/'))==['Phase1/01-Fit-Coupons.3mf','Phase1/02-S22-Gauge.3mf'],'Phase 1')
    check(sum(n.endswith('.3mf') for n in z.namelist())==28,'V10 queue')
    for n in z.namelist():
        check(z.read(n)==(v10/n).read_bytes(),n)
        if not n.endswith('.3mf'):continue
        with ZipFile(io.BytesIO(z.read(n))) as plate:
            doc=ET.fromstring(plate.read('3D/3dmodel.model'))
            for obj in doc.findall('.//{*}object'):
                num=int(obj.get('name')[1:4])
                check(num not in (4,5,10,11,20,58),'Retired part')
                if num==2 or 21<=num<=30:
                    xy=np.array([[float(v.get(i)) for i in 'xy'] for v in obj.findall('.//{*}vertex')])
                    dia=2*np.linalg.norm(xy-2.6,axis=1)
                    check(np.allclose([dia.min(),dia.max()],[3.25,5.2]),'Spacer dimensions')
s=(root/'index.html').read_text()
for target in re.findall(r'(?:href|src)="([^"]+)"',s):
    if target.startswith('https://github.com/raphaelcharriez/marc/'):
        target=re.sub('^https://github.com/raphaelcharriez/marc/(tree|blob)/main/','',target)
    if target.startswith('https:'):continue
    if target.startswith('#'):
        check(len(target)==1 or 'id='+target[1:] in s,target)
    else:check((root/target).exists(),target)
for f in re.findall(r":'([^']+)'",s.split("choices('.playlist',")[1].split('},')[0]):
    check((root/'marc'/(f+'.mp4')).exists(),f)
for f in ['v8/S22/Marc','v8/V8.4/Modules','v10/Power','v10/Deck']:
    check((root/'marc'/(f+'.png')).exists(),f)
print('V10 office archive, spacer dimensions and landing page targets verified locally')
