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
# Favor the stock pack. Remove bridge, screws and mock leads. Retain tub, deck and actuator.
g['Regulator reserve']=solid(86,-24,-12,18.5,30,22)
for n in ['pack -41','pack 1','Pack bridge','85 rocker lead']:del g[n]
tub=g['A8 Tub']
pack=solid(36,-20,-15,73,56,20)
opening=solid(36,-20,-15.4,74,57,42)
for x in (5,68):opening+=B(x,-50,7.8,5.8,-15.4,20)
tray=tub-opening
tray+=B(36,-20,76,59,-17.4,-15)
for x in (-1.8,73.8):tray+=B(x,-20,1.6,57,-16,-7)
for y in (-49.25,9.25):
 for x in (19,58):tray+=B(x,y,14,1.5,-16,-7)
strap=B(36,-44.5,74,15.6,6.6,9)+B(35,-20,12,42,6.6,9)
for x in (5,68):
 for y,h in [(-49,17.6),(-40,14)]:
  strap+=C(x,y,3.8,6.6,h)
  strap-=C(x,y,1.28,6,19)
for x in (-6,77):
 strap+=B(x+ (1 if x<0 else -1),-45,9.4,8,6.6,9)
 strap-=C(x,-45,1.7,6,10)
 tray-=B(x,-45,8,8.6,6.6,20)
 tray+=C(x,-45,3.9,-17.5,6.6)
 tray-=C(x,-45,1.28,-1,7)
g['A8 Tub']=tray
g['A8 Pack']=pack
g['Saddle']=strap
def line(pts,r):
 balls=[M.sphere(r,16).translate(p) for p in pts]
 return M.batch_boolean([(a+b).hull() for a,b in zip(balls,balls[1:])],md.OpType.Add)
g['85 rocker lead']=line([(42,11,0),(49,11,2),(55,10,9),(68,6,10),(69,6,20),(76,6,20),(78,7,15),(78,10,9),(82,15,8),(89,18,10),(90,20,11.21)],1.75)
tray-=sum((turn(g['L encoder'].minkowski_sum(M.sphere(.5,8)),q) for q in [-12,-6,0,6,12]),M()).hull()
g['A8 Tub']=tray
