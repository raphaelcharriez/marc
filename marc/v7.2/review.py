from pathlib import Path
import sys
sys.path.insert(0,'../S11')
from design import *
base=Path(__file__).resolve().parent
shell={p.stem:importmesh(p) for p in (base/'scene').glob('*.stl') if not p.name.startswith('guide_')}
wheel={p.stem[7:]:importmesh((base/'rocker'/p.name) if (base/'rocker'/p.name).exists() else p) for p in [*Path('scene').glob('rocker_*.stl'),*(base/'rocker').glob('rocker_M*'),*(base/'rocker').glob('rocker_P*')]}
with open(base/'access.csv','w') as f:
 w=csv.writer(f);w.writerow(['part','travel_mm','overlaps'])
 for db2,steps in [(wheel,[('Medallion',(0,1,0)),('PanelScrew',(0,1,0)),('08_cover',(0,1,0))]),(shell,[('PortPlug',(1,0,0)),('BackScrew',(1,0,0)),('23_back',(1,0,0)),('21_mask',(-1,0,0))])]:
  for prefix,d in steps:
   names=[n for n in db2 if n.startswith(prefix)]
   assert names
   group={n:db2.pop(n) for n in names}
   for dist in [.1,.5,1,2,3,4,5,6,8,10,12,14,16,18,20,25,30,40]:
    errors=[n+'/'+m for n,g in group.items() for m,b in hits(g.translate(tuple(i*dist for i in d)),db2)]
    w.writerow([prefix,dist,' '.join(errors)])
 for a in range(-25,26):
  g=shell['27_collar'].translate((2,0,0)).rotate((0,0,a)).translate((-2,0,0))
  w.writerow(['neck yaw deg',a,' '.join(n for n,b in hits(g,{k:shell[k] for k in ('26_cowl','29_spindle','6805','shim')}) )])
for k in (-1,1):
 for name,g in [('cowl',C(-32,k*56,1.5,21,26)+C(-32,k*56,2.85,26,27.65)+C(-32,k*56,1.2,14,21)),('lower',C(-32,k*56,1.2,-20.5,-10.5))]:
  print(name,list(hits(g,shell)))
 for x in (5,50):
  print('guide',x,k,list(hits(C(x,k*61.25,2.85,24.4,25.75),shell)))
