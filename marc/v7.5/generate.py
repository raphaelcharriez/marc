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
from collections import Counter
import shutil
def plate75(n,items):plate(str(base/'plates'/n),items.split())
# Body deck retained, obsolete rails omitted.
for n in ['14_deck','16_post1']:
 shutil.copy(base.parent/'v7.2/kit'/(n+'.stl'),out)
plate75('13-Deck','14_deck 16_post1 16_post1')
# Checks against actual exported chassis and moving geometry
s=base.parent/'v7.4/scene'
allfixed={p.stem:importmesh(p) for p in s.glob('*.stl') if not p.stem.startswith('guide_')}
allfixed.update({p.stem:importmesh(p) for p in (base.parent/'v7.4/routes').glob('*.stl')})
reg=B(92.75,23,16.2,45,3,23)
assert not list(hits(reg,allfixed))
emit('ServoBEC-gauge',reg,(0,90,0))
stl(base/'analysis'/'Regulator.stl',reg)
plate75('07-Regulator-gauge','ServoBEC-gauge')
# Spring preload rings slip over the stops
for h in [.4,.8,1.2,1.6]:
 name='Shim-'+str(int(h*10))
 g=ring(0,4.65,3.1,0,h)
 emit(name,g)
 for sign in [-1,1]:
  for x in [5,50]:
   r=g.translate((x,sign*61.25,21-h))
   assert not list(hits(r,allfixed))
   for side in [1]:
    ob=r if sign==1 else r.mirror((0,1,0))
    assert not list(hits(ob,{p.stem:importmesh(p) for p in s.glob('guide_*.stl') if 'spring' not in p.stem}))
    for p in Path('scene').glob('slider_*.stl'):
     assert not list(hits(ob,{'carrier':importmesh(p).translate((0,0,2.2))}))
 plate75('40-Optional-'+format(int(h*10),'02')+'-tenths',' '.join([name]*4))
# keep gauges from P2 without its duplicated disc
for n in ['fit','horn_check','insert_check']:
 shutil.copy(Path('kit')/(n+'.stl'),out)
plate75('04-Hardware-fit','fit horn_check insert_check')
