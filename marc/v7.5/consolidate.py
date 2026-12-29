import csv,zipfile,shutil
from pathlib import Path
from collections import Counter
import xml.etree.ElementTree as ET
listing=[]
def plate(r,k,n):
 f=next(Path('../v7.'+str(r)).glob(k+'-*.3mf'))
 to=Path('plates',n+'-'+f.stem[len(k)+1:]+'.3mf')
 shutil.copy(f,to)
 for o in ET.fromstring(zipfile.ZipFile(f).read('3D/3dmodel.model')).findall('.//{*}object'):
  src=f.parent/'kit'/(o.get('name')+'.stl')
  assert src.is_file(),src
  shutil.copy(src,'kit')
for k,n in zip('A R S B-R B-L C D E F G H J M N O P Q T U'.split(),'01 03 05 21-R 22-L 30 31 32 33 34 35 36 23 24 25 17 18 19 20'.split()):plate(2,k,n)
for k,n in zip('01 02 03 04 05 06'.split(),'02 10 11 12 14 06'.split()):plate(4,k,n)
for f in sorted(Path('plates').glob('*.3mf')):
 doc=ET.fromstring(zipfile.ZipFile(f).read('3D/3dmodel.model'));assert doc.get('unit')=='millimeter'
 objs={o.get('id'):o for o in doc.findall('.//{*}object')}
 counts=Counter();bounds=[]
 for i in doc.findall('.//{*}item'):
  o=objs[i.get('objectid')];n=o.get('name');counts[n]+=1
  assert Path('kit',n+'.stl').exists()
  x,y,z=map(float,i.get('transform').split()[-3:]);pts=list(zip(*[tuple(float(t.get(k)) for k in 'xyz') for t in o.findall('.//{*}vertex')]))
  assert abs(min(pts[2])+z)<.001
  a,b=x+min(pts[0]),y+min(pts[1]);c,d=x+max(pts[0]),y+max(pts[1])
  assert a>=0 and b>=0 and max(c,d)<242
  assert all(c<=l or a>=r or d<=u or b>=v for l,u,r,v in bounds)
  bounds.append((a,b,c,d))
 for n,q in counts.items():
  id=f.name[:2]
  stage='Gauge' if id<'10' or n=='InertPack' else 'Shim option' if id=='40' else 'Lock only' if 'lock_' in n else 'Spring only' if n.endswith(('lower','stop')) and n!='28_stop' else 'Installed'
  mat={'14':'TPU','23':'TPU','31':'Black PETG','34':'TPU','36':'Translucent PETG'}.get(id,'PETG')
  listing.append([f.name,n,q,stage,mat])
with open('Print.csv','w') as f:
 w=csv.writer(f);w.writerow(['Plate','STL','Qty','Use','Material']);w.writerows(listing)
print(len(set(q[0] for q in listing)),len(list(Path('kit').glob('*.stl'))),Counter(x[3] for x in listing))
print({s:sum(q[2] for q in listing if q[3]==s) for s in set(q[3] for q in listing)})
