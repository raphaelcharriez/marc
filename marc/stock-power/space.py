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
for n in ['Pack bridge','pack 1','pack -41']:g.pop(n,None)
g={n:a for n,a in g.items() if not n.startswith(('Wire','85 logic','85 rocker'))}
# 2 mm grid across lower interior. A solid sample inside a box rules it out.
x,y,z=np.arange(-39,106,2),np.arange(-53,54,2),np.arange(-17,28,2)
grid=np.zeros((len(x),len(y),len(z)),bool)
for name,a in g.items():
 lo,hi=np.array(a.bounding_box()).reshape(2,3)
 if not (all(lo<[106,54,28]) and all(hi>[-39,-53,-17])):continue
 for k in np.where((z>lo[2])&(z<hi[2]))[0]:
  occ=np.zeros(grid.shape[:2],bool)
  for poly in a.slice(float(z[k])).to_polygons():
   for (l,m),(u,v) in zip(poly,np.roll(poly,1,axis=0)):
    if m==v:continue
    j=np.where((m>y)!=(v>y))[0]
    if len(j):occ[:,j]^=x[:,None]<(l+(y[j]-m)*(u-l)/(v-m))
  grid[:,:,k]|=occ
from itertools import permutations
with open('Space.csv','w') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['X','Y','Z','positions','without sampled obstruction'])
 for dims in [(73,56,20),(70,55,36),(46.25,19.5,16.25)]:
  for orient in sorted(set(permutations(dims))):
   mask=grid
   for j,size in enumerate(orient):
    n=int(np.ceil(size/2))
    if n>mask.shape[j]:mask=np.ones((0,),bool);break
    mask=np.lib.stride_tricks.sliding_window_view(mask,n,j).any(-1)
   w.writerow([*orient,mask.size,int((~mask).sum())])
