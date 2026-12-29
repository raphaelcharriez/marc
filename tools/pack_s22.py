"""Build a portable kit from the reviewed files without copying private runs."""
from pathlib import Path
import csv, io, zipfile, xml.etree.ElementTree as ET
root=Path(__file__).resolve().parents[1]
source=root/'marc/v8/S22'
office=root/'office'
kit=office/'S22'
assets={k:kit/k for k in ['Bench.pdf','Blank.csv','Start.html','Retention.png','Access.png','Prompts.md']}
assets['Print.csv']=source/'Print.csv'
manifest=list(csv.DictReader(assets['Print.csv'].open()))
for plate in {r['plate'] for r in manifest}:
    name='plates/'+plate+'.3mf'
    assets[name]=source/name
    with zipfile.ZipFile(assets[name]) as z:
        assert z.testzip() is None
        model=ET.fromstring(z.read('3D/3dmodel.model'))
        assert model.get('unit')=='millimeter'
        items=model.findall('.//{*}item')
        rows=[r for r in manifest if r['plate']==plate]
        assert len(items)==len(rows)
        for obj,r in zip(model.findall('.//{*}object'),rows,strict=True):
            assert obj.get('name')==r['part']
            for axis in 'xyz':
                vals=[float(v.get(axis)) for v in obj.findall('.//{*}vertex')]
                assert abs(max(vals)-min(vals)-float(r[axis+'_mm']))<.006
assert len(manifest)==5 and len(assets)==10
for name in ['Access.png','Retention.png']:
    assert assets[name].read_bytes()==(source/name).read_bytes()
for path in assets.values():
    assert b'/Users/' not in path.read_bytes(),path
target=office/'Marc-S22-Office.zip'
with zipfile.ZipFile(target,'w',zipfile.ZIP_DEFLATED) as z:
    for k,v in sorted(assets.items()):
        z.write(v,'Marc-S22/'+k)
with zipfile.ZipFile(target) as z:
    assert z.testzip() is None
    for k,v in assets.items():
        assert z.read('Marc-S22/'+k)==v.read_bytes()
print('Verified 3 plates, 5 objects and 10 files in the office ZIP.')
