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
# clipped mating specimens
rail=part('15_rails')
tray=part('17_cassette')
area=B(38,15,13,12,-27,-14)
emit('LockRail',rail^area)
emit('LockTray',tray^area)
emit('BossTest',B(0,0,13,13,0,6.4)-C(0,0,1.25,-1,7))
emit('SeatTest',B(0,0,13,13,0,2.5)-C(0,0,1.75,-1,4))
plate72('01-Joints','LockRail LockTray BossTest SeatTest')
emit('Rails74',rail)
emit('Tray74',tray)
emit('Shelf',part('Power_Shelf'))
emit('InertPack',part('Power_Pack'))
plate72('02-Belly','Rails74 Tray74 Shelf InertPack')
emit('Cowl74',part('26_cowl'),(180,0,0))
plate72('03-Cowl','Cowl74')
emit('Carrier',part('Power_Carrier'),(0,-90,0))
emit('Hood74',part('Power_Hood'),(0,90,0))
plate72('04-Rear','Carrier Hood74')
emit('Grommet',part('Power_Grommet'),(0,-90,0))
plate72('05-TPU','Grommet')
items=[]
for n in ['Adapter','UBEC','Fuse','Latch','Alarm','Button','XT30']:
 emit(n,part('Power_'+n),(0,90,0) if n in ('Adapter','UBEC','Latch') else (0,0,0))
 items.append(n)
plate72('06-Gauges',' '.join(items))
db={p.stem:importmesh(p) for p in (base/'scene').glob('*.stl') if not p.stem.startswith('guide_')}
with open(base/'withdrawal.csv','w') as f:
 w=csv.writer(f);w.writerow(['module','offset_mm','overlap'])
 for direction,items in [((0,0,-1),[n for n in db if n.startswith('TrayBolt')]),((0,0,-1),['17_cassette','Power_Pack','Power_Alarm','Power_Shelf']),((1,0,0),[n for n in db if n.startswith('Bolt_') and not n.endswith('_2')]),((1,0,0),['Power_Hood','Power_Button']),((1,0,0),[n for n in db if n.startswith('Bolt_') and n.endswith('_2')]),((1,0,0),['Power_Carrier','Power_Latch','Power_UBEC','Power_Adapter','Power_Leads'])]:
  group={k:db.pop(k) for k in items}
  for d in [0.1,0.5,*range(1,46)]:
   errs=[n+'/'+m for n,g in group.items() for m,b in hits(g.translate(tuple(d*h for h in direction)),db)]
   w.writerow([items[0],d,' '.join(errs)])
