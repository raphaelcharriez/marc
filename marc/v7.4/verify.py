import zipfile,xml.etree.ElementTree as ET,csv
from pathlib import Path
from itertools import combinations
files=sorted(Path('.').glob('*.3mf'))
with open('print-list.csv','w') as f:
 w=csv.writer(f);w.writerow(['file','part','length_mm','width_mm','height_mm'])
 for p in files:
  root=ET.fromstring(zipfile.ZipFile(p).read('3D/3dmodel.model'))
  assert root.get('unit')=='millimeter'
  objs={o.get('id'):o for o in root.findall('.//{*}object')}
  rect=[]
  for i in root.findall('.//{*}item'):
   o=objs[i.get('objectid')];x,y,z=map(float,i.get('transform').split()[-3:])
   pts=[[float(v.get(c)) for c in 'xyz'] for v in o.findall('.//{*}vertex')]
   u,v,h=map(max,zip(*pts));assert abs(min(r[2] for r in pts))<.001
   assert x+u<241 and y+v<241
   rect.append((x,y,x+u,y+v))
   w.writerow([p.name,o.get('name'),round(u,2),round(v,2),round(h,2)])
  for a,b in combinations(rect,2):assert a[2]<=b[0] or b[2]<=a[0] or a[3]<=b[1] or b[3]<=a[1]
for n,count in [('poses',130),('yaw',663)]:
 rows=list(csv.DictReader(open(n+'.csv')));assert len(rows)==count and not any(r['overlaps'] for r in rows)
print(len(files),len(list(Path('kit').glob('*stl'))))
import re
for n,count in [('withdrawal',282),('cables',390)]:
 rows=list(csv.reader(open(n+'.csv')))[1:];assert len(rows)==count and not any(r[-1] for r in rows)
for fn in re.findall(r'(?:src|href)=["\x27]([^"\x27]+)',Path('Start.html').read_text()):
 assert fn.startswith('https://') or Path(fn).is_file(),fn
assert not any(l.startswith(('internal','fixed','hardware')) for l in Path('results.log').read_text().splitlines())
