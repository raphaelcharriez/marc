from pathlib import Path
import sys
out=Path(__file__).resolve().parent
sys.path.insert(0,'../S11')
from prototype import *
rot={};sl={}
for p in Path('scene').glob('*.stl'):
 group,key=p.stem.split('_',1)
 if group=='rocker':rot[key]=importmesh(p)
 if group=='slider':sl[key]=importmesh(p)
del fixed['bay'];fixed['Pack envelope']=B(0,0,65,32,-15.3,9.7)
exec((out/'style.py').read_text())
exec((out/'joints.py').read_text())
exec((out/'power.py').read_text());exec((out/'mounts.py').read_text())
for n,g in fixed.items():
 stl(out/'scene'/(n+'.stl'),g)
for n,g in hardware.items():stl(out/'scene'/('guide_'+n+'.stl'),g)
def report(k,n,g,targets):
 for m,b in hits(g,targets):print(k,n,m,b.ravel().tolist(),flush=True)
rest=dict(fixed)
for n in fixed:report('fixed',n,rest.pop(n),rest)
with open(out/'poses.csv','w') as f:
 w=csv.writer(f);w.writerow(['side','stroke','angle','overlaps'])
 for sign in [1,-1]:
  def side(g):return g if sign==1 else g.mirror((0,1,0))
  frame=dict(fixed)
  for n,g in hardware.items():
   report('hardware',n,side(g),fixed)
   frame[n]=side(g)
  for z in [-2.2,-1.1,0,1.1,2.2]:
   for x in [5,50]:frame['spring'+str(x)]=side(ring(x,3.745,3.19,3.4+z,21,61.25))
   def move(g):return side(g.translate((0,0,z)))
   a=[n+'/'+k for n,g in sl.items() for k,b in hits(move(g),frame)]
   for angle in range(-8,5):
    issues=a+[n+'/'+k for n,g in rot.items() for k,b in hits(move(g.translate((-28,0,0)).rotate((0,angle,0)).translate((28,0,0))),frame)]
    w.writerow([sign,z,angle,' '.join(issues)]);f.flush()
assert max(g.bounding_box()[1]*-1 for g in [*rot.values(),*sl.values()])<0
heads={n:g for n,g in fixed.items() if n.startswith(('20_','21_', '22_', '23_', 'Cheek','Ear','S23'))}
with open(out/'yaw.csv','w') as f:
 w=csv.writer(f);w.writerow(['yaw_deg','stroke','rocker','overlaps'])
 for yaw in range(-25,26):
  turned={n:g.translate((2,0,0)).rotate((0,0,yaw)).translate((-2,0,0)) for n,g in heads.items()}
  for angle in range(-8,5):
   up={n:g.translate((-28,0,0)).rotate((0,angle,0)).translate((28,0,2.2)) for n,g in rot.items()}
   up.update({'L'+n:g.mirror((0,1,0)) for n,g in list(up.items())})
   up['cowl']=fixed['26_cowl']
   w.writerow([yaw,2.2,angle,' '.join(n+'/'+m for n,g in turned.items() for m,b in hits(g,up))])
