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
# Datum feet inside the nominal 59.5 x 32.5 pocket
tray=solid(40,-20,-15.5,58.6,31.6,.8)
tray+=solid(37.5,-20,-15,53.4,26.6,17.8)-solid(37.5,-20,-15.2,50.6,23.6,19)
tray-=solid(64,-20,-13,5,15,18)
dummy=solid(37.5,-20,-14.7,50,23,17.5)
# New detachable roof replaces P058 at the same post height.
cap=g.pop('Pack bridge')+solid(37.5,-20,3,53,26.4,2)
cap-=solid(61,-20,2,11,14,4)
g['Regulator gauge']=solid(86,-24,-12,18.5,30,22)
plug=solid(60,-20,5.2,22,12,8)
parts={'P085 tray':tray,'P086 roof':cap,'P087 plug gauge':plug,'P083 gauge':dummy}
remove=['pack 1','pack -41','A8 Lid','23_back','22_frame','27_collar','28_stop','shim','6805','A8 Shelf','A8 S3 Zero','A8 Zero clearance','85 logic lead','Wire Logic','29_spindle','collar (10, -20)']
with open('Fit.csv','w') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['part','static','vertical path after access'])
 for n,a in parts.items():
  static=list(hits(a))+[k for k,b in parts.items() if k!=n and abs((a^b).volume())>.001]
  up=set(k for i in range(61) for k,v in hits(a.translate((0,0,i)),remove))
  print(n,static,up)
  w.writerow([n,len(static),len(up)])
printables={'P085-Tray':tray,'P086-Roof':cap,'P087-Plug-gauge':plug}
src=Path('../v8/V8.7/build.py').read_text()
exec(src[src.index('for n,a in printables.items():'):].replace('00C-cradle-PETG','31-Retention-PLA'))
assert len(tray.decompose())==len(cap.decompose())==1
for n,a in parts.items():
 assert not list(hits(a))
 assert all(abs((a^b).volume())<.001 for k,b in parts.items() if k!=n)
 assert not any(list(hits(a.translate((0,0,i)),remove)) for i in range(61))
Path('geometry').mkdir(exist_ok=True)
for n,a in {**parts,'P084 regulator':g['Regulator gauge']}.items():stl(Path('geometry')/(n+'.stl'),a)
