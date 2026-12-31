from model import *
from itertools import product
g['A8 Tub']=read(Path('../v9.2/geometry/Tub.stl'))
g['A8 Tie']=read(Path('../v9.2/geometry/Beam.stl'))
for k in ['A8 Pack','A8 Drive BEC','Wire Pack mock lead']:del g[k]
def solid(x,y,z,l,w,h):return B(x,y,l,w,z,z+h)
def hits(a,skip=[]):
 x,y=np.array(a.bounding_box()).reshape(2,3)
 for k,b in g.items():
  if k in skip:continue
  u,v=np.array(b.bounding_box()).reshape(2,3)
  if all(x<v) and all(y>u):
   vol=abs((a^b).volume())
   if vol>.001:yield k,round(vol,4)
reserve=solid(37,-20,-15.5,50,23,17.5)
reg=solid(86,-24,-12,18.5,30,22)
removed=['A8 Lid','23_back','22_frame','27_collar','28_stop','shim','6805']
with open('Clearance.csv','w') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['Gauge','Installed overlaps','Lift obstructions','After removal'])
 for k,a,skip in [('Battery',reserve,['A8 Shelf','Pack bridge','A8 S3 Zero','A8 Zero clearance','85 logic lead','Wire Logic']),('Buck',reg,['85 bridge'])]:
  static=list(hits(a))
  obs={t for i in range(61) for t,v in hits(a.translate((0,0,i)))}
  left=obs-set(skip+removed)
  w.writerow([k,len(static),', '.join(sorted(obs)),len(left)])
  assert not static and not left
printables={'P083-Pack-space':reserve,'P084-Reg-space':reg.rotate((0,90,0))}
src=Path('../v8/V8.7/build.py').read_text()
exec(src[src.index('for n,a in printables.items():'):].replace('00C-cradle-PETG','30-Power-space-PLA'))
