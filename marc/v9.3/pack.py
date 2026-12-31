from pathlib import Path as P
import csv,zipfile,xml.etree.ElementTree as E
from collections import Counter
seen=[]
for p in sorted(P('plates').glob('*.3mf')):
 with zipfile.ZipFile(p) as z:
  assert z.testzip() is None
  model=E.fromstring(z.read('3D/3dmodel.model'))
  assert model.get('unit')=='millimeter'
  objs={o.get('id'):o for o in model.findall('.//{*}object')}
  for item in model.findall('.//{*}item'):
   o=objs.pop(item.get('objectid'));seen.append(o.get('name').split()[0])
   vs=o.findall('.//{*}vertex')
   tri=o.findall('.//{*}triangle')
   edges=Counter()
   for t in tri:
    a,b,c=[int(t.get(k)) for k in ('v1','v2','v3')]
    assert 0<=min(a,b,c) and max(a,b,c)<len(vs)
    edges.update([(a,b),(b,c),(c,a)])
   assert edges and all(n==1 and edges[b,a]==1 for (a,b),n in edges.items()),o.get('name')
  assert not objs
assert seen==[f'P{i:03}' for i in range(1,83)]
assert len(list(P('plates').glob('*.3mf')))==29
doc=P('START.html').read_text()
assert all(p.name in doc for p in P('plates').glob('*3mf'))
files=[P('START.html'),P('Manual.pdf'),P('README.md'),*P('.').glob('*.png'),*P('.').glob('*.csv'),*P('plates').glob('*.3mf')]
out=P('../../office/Marc-V93.zip')
with zipfile.ZipFile(out,'w',8) as z:
 for p in files:z.write(p,'Marc-V93/'+str(p))
 z.write('../v9.2/Marc-V9.2.blend','Marc-V93/Marc-V9.2.blend')
with zipfile.ZipFile(out) as z:assert z.testzip() is None
print(len(files)+1,'entries',len(seen),'objects')
