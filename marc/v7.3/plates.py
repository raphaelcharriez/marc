from pathlib import Path
import sys,zipfile,xml.etree.ElementTree as ET
sys.path.insert(0,'../S11')
from design import *
base=Path(__file__).resolve().parent
out=base/'kit'
src=Path('../S11/plates.py').read_text()
exec(src[src.index('def plate'):src.index("plate('01-Fit'")].replace('>173','>241').replace('y+l<215','y+l<241'))
def emit(name,g,rot=(0,0,0)):
 g=g.rotate(rot)
 assert len(g.decompose())==1,name
 a,b,c,*_=g.bounding_box()
 stl(out/(name+'.stl'),g.translate((-a,-b,-c)))
def part(n):return importmesh(base/'scene'/(n+'.stl'))
def wheel(n):return importmesh(base/'rocker'/('rocker_'+n+'.stl'))
def plate72(n,items):plate(str(base/n),items.split())
# Blocks are strictly sizing gauges.
emit('PackDummy',part('Power_Pack'))
emit('Cassette73',part('17_cassette'))
emit('Shelf',part('Power_Shelf'))
emit('Hood',part('Power_Hood'),(0,90,0))
plate72('A-Dead-pack','PackDummy Cassette73 Shelf')
plate72('B-Rear-hood','Hood')
items=[]
for n in ['Adapter','UBEC','Fuse','Latch','Alarm','Button','XT30']:
 emit(n,part('Power_'+n),(0,90,0) if n in ('Adapter','UBEC','Latch') else (0,0,0))
 items.append(n)
plate72('C-Board-gauges',' '.join(items))
db={p.stem:importmesh(p) for p in (base/'scene').glob('*.stl') if not p.stem.startswith('guide_')}
with open(base/'withdrawal.csv','w') as f:
 w=csv.writer(f);w.writerow(['module','offset_mm','overlap'])
 for direction,items in [((0,0,-1),['17_cassette','Power_Pack','Power_Alarm','Power_Shelf']),((1,0,0),['Power_Hood'])]:
  for d in [0.1,0.5,*range(1,46)]:
   errs=[n+'/'+m for n in items for m,b in hits(db[n].translate(tuple(d*h for h in direction)),{k:v for k,v in db.items() if k not in items})]
   w.writerow([items[0],d,' '.join(errs)])
