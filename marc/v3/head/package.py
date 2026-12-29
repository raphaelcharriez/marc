import zipfile, csv, json,xml.etree.ElementTree as ET,collections,pathlib
P=pathlib.Path
def match(prefix,globs):return [p for pat in globs.split() for p in P(prefix).glob(pat) if p.is_file()]
d=P('head')
counts=collections.Counter()
for p in d.glob('print/*.3mf'):
 with zipfile.ZipFile(p) as z:
  root=ET.fromstring(z.read('3D/3dmodel.model'))
  for o in root.findall('.//{*}object'):
   counts[o.get('name')]+=1
   ts=[tuple(int(t.get(k)) for k in ['v1','v2','v3']) for t in o.findall('.//{*}triangle')]
   edges=collections.Counter((i,j) for v in ts for i,j in zip(v,v[1:]+v[:1]))
   assert all(i!=j and k==edges[j,i]==1 for (i,j),k in edges.items())
assert counts=={r['file']:int(r['count']) for r in csv.DictReader(open(d/'print-list.csv'))}
for n in ['sweep','intersections','removal']:assert len(list(csv.reader(open(d/(n+'.csv')))))==1
print('Checked',sum(counts.values()),'objects')

base=match('head','*.md *.csv *.png print/*')
prior=match('chassis','*.md *.csv *.png print/*')+match('module','README.md *.png hardware.csv print/0[0-8]*.stl')
full=base+prior+match('head','*.blend *.py scene.json scene/*.stl')+match('chassis','*.blend *.py scene.json scene/*.stl')+match('module','*.py scene.json scene/*.stl *.blend')+match('rise','motion.csv candidate.xml model.py trials.py cycle.py evaluate.py ctrl.py')+[P('lift.xml'),P('parts.csv')]
for n,pack in [('Head-print-kit',base),('Marc-3.4',full)]:
 p=d/(n+'.zip')
 with zipfile.ZipFile(p,'w',zipfile.ZIP_DEFLATED) as z:
  for f in pack:
   if f.name!='adjust.py':z.write(f)
 with zipfile.ZipFile(p) as z:
  assert not z.testzip(); print(n,len(z.namelist()),p.stat().st_size)
