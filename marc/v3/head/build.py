"""Marc 3.3. Module +Z outboard. Chassis +Z up. All units mm."""
from pathlib import Path
import manifold3d as md, numpy as np, csv,struct, json,itertools
from collections import Counter
M=md.Manifold
root=Path(__file__).parent
for folder in ('print','scene'): (root/folder).mkdir(exist_ok=True)
def C(x,y,r,a,b,n=80):return M.cylinder(b-a,r,r,n).translate((x,y,a))
def B(x,y,w,h,a,b):return M.cube((w,h,b-a),True).translate((x,y,(a+b)/2))
def pill(x,u,r,a,b):return (C(x,0,r,a,b)+C(u,0,r,a,b)).hull()
def ring(x,ro,ri,a,b,y=0):return C(x,y,ro,a,b,144)-C(x,y,ri,a-1,b+1,96)
def D(x,y,a,b,c):return C(x,y,1.5+c/2,a,b)^B(x,y-1,6,4+c,a-1,b+1)
parts={};meta={}
def add(n,g,color,layer,printable=True,flip=False):
 assert g.status()==md.Error.NoError and g.volume()>0,n
 parts[n]=g;meta[n]=[color,layer,printable,flip]
def stl(p,g):
 mesh=g.to_mesh();v=mesh.vert_properties[:,:3].astype(float);t=mesh.tri_verts
 a,b,c=v[t].transpose(1,0,2);cross=np.cross(b-a,c-a)
 norm=np.linalg.norm(cross,axis=1)
 assert np.all(norm>1e-10),(p,norm.min())
 edges=Counter((int(a),int(b)) for tri in t for a,b in zip(tri,np.roll(tri,-1)))
 assert all(n==1 and edges[b,a]==1 for (a,b),n in edges.items()),p
 with open(p,'wb') as f:
  f.write(struct.pack('<80sI',b'Marc 3.3 bench mm',len(t)))
  for normal,vs in zip(cross/norm[:,None],v[t]):f.write(struct.pack('<12fH',*normal,*vs.flatten(),0))
def printfile(n,g,flip=False):
 if flip:g=g.rotate((180,0,0))
 x,y,z,*_=g.bounding_box()
 assert len(g.decompose())==1,n
 stl(root/'print'/(n+'.stl'),g.translate((-x,-y,-z)))
# Side-module local coordinates: X rearward, Y up, Z outboard.
def world(g,k=1):
 g=g.mirror((0,1,-1)).translate((0,74.5,0))
 return g if k==1 else g.mirror((0,1,0))
def importmesh(path):
 data=path.read_bytes();N=struct.unpack_from('<I',data,80)[0]
 t=np.ndarray((N,3,3),dtype='<f4',buffer=data,offset=96,strides=(50,12,4))
 v,i=np.unique(t.reshape(-1,3),axis=0,return_inverse=True)
 return M(md.Mesh(v.astype(np.float32),i.reshape(-1,3).astype(np.uint32)))
# Head axis at x=-22, z=92. Local u towards camera end, v up, d aft.
from math import *
base=root.parent/'chassis'
scene=json.loads((base/'scene.json').read_text())
lower={n:importmesh(base/'scene'/(n+'.stl')) for n in scene}
def rr(w,h,r,a,b,x=0,y=0):
 return M.batch_hull([C(x+i*(w/2-r),y+j*(h/2-r),r,a,b,72) for i,j in itertools.product([-1,1],repeat=2)])
def head(g):return g.rotate((90,0,0)).rotate((0,0,90)).translate((-22,0,92))
def mount(g):return g.translate((-22,0,0))
def P(n,g,c,j,rot=(0,0,0),pose=head):
 add(n,pose(g),c,j,False)
 printfile(n,g.rotate(rot))
def proxy(n,g,c,j,pose=head):add(n,pose(g),c,j,False)
def roundend(w,h,r,a,b,t):
 # outer rim with a quarter round return to the planar end
 rings=[rr(w,h,r,b-.06,b)]
 for ang in range(0,91,15):
  u=t*(1-cos(radians(ang)));d=a+t-t*sin(radians(ang))
  rings.append(rr(w-2*u,h-2*u,r-u,d,d+.03))
 return M.batch_hull(rings)
def xyhole(g,x,y,r,a,b):
 return g-C(x,y,r,a,b)
# Phone captured by front lip and two removable padded bridges.
lip=roundend(176,94,23,-38,-20,7)-rr(170.6,88.6,20.3,-35.6,-19)-rr(141.6,66.8,10,-40,-34)
for k in [-1,1]:
 for t in [-1,1]:
  lip+=B(k*79,t*17,9,9,-35.7,-20)
  lip-=C(k*79,t*17,1.04,-30,-19)
  lip+=C(k*40,t*39.6,3.8,-35.7,-26.5)
  lip-=C(k*40,t*39.6,.88,-34,-25)
  lip+=B(k*74.7,t*10,2.2,8,-35.7,-28)
  lip+=B(k*40,t*37.2,11,2.6,-35.7,-27)
 # openings on short ends of the handset
 for v in [-10,-5,0,5,10]:
  lip-=B(86*k,v,8,2.1,-32.5,-25.5)
P('20_bezel',lip,'ivory',-3)
proxy('S23',rr(146.3,70.9,10.1,-35.15,-27.55),'ink',-2)
for i in [-1,0,1]:proxy('camera'+str(i),C(61,i*16,7,-27.55,-24.05),'dark',-2)
for k in [-1,1]:
 g=rr(10,86,3,-26.5,-24)
 for j in [-1,1]:g-=C(0,j*39.6,1.2,-27,-23)
 if k==1:printfile('21_bridge',g)
 proxy('Bridge'+str(k),g.translate((40*k,0,0)),'sage',-1)
# Open structural frame with internal front and rear fastening lugs.
mid=rr(176,94,23,-20,20)-rr(171,89,20.5,-21,21)
for k in [-1,1]:
 for j in [-1,1]:
  mid+=B(k*80,j*17,12,9,-20,-16)
  mid-=C(k*79,j*17,1.4,-21,-15)
  mid+=B(k*81,j*8,10,8,10,20)
  mid-=C(k*80,j*8,1.04,11,21)
 # ear root aperture and cable passage
# direct global coordinates simplify machining floor & roof
mid=head(mid)
for k in [-1,1]:
 mid-=C(-22,47*k,12.2,134,142)
 for u in (-1,1):mid-=C(-22,47*k+u*15,1.14,134,142)
 for x in [-12,12]:mid-=C(-22+x,k*20,1.42,43,50)
 mid-=C(-22+10,k*24,1.8,43,51)
# central aperture for inverted servo
mid-=rr(15,27,2,43,49,-22,5)
# U-shaped servo cradle with strap apertures
for k in [-1,1]:
 mid+=B(-22+k*8,5,3.2,26,47,61)
 for y in (-2,12):mid-=B(-22+k*8,y,6,4,55,57)
# removable C3 plate carried inside the rear cover
P('22_frame',mid,'ivory',0,(0,-90,0),lambda x:x)
back=roundend(176,94,23,-38,-20,13)-roundend(171,89,20.5,-35.5,-18,10.5)
for k in [-1,1]:
 for j in [-1,1]:
  back+=B(k*80,j*8,8,7,-34,-20)
  back-=C(k*80,j*8,1.42,-39,-19)+C(k*80,j*8,2.85,-39,-30)
 for i in range(-5,6):back-=rr(3,12,1.48,-40,-33,i*7,k*25)
# radio pads on inside with through-slots for a removable strap
for x in [-7,7]:
 back+=B(x,0,4,14,-35.7,-32.5)
 for y in [-11,11]:back-=B(x,y,3.8,1.9,-40,-31)
P('23_back',back,'ivory',3,pose=lambda g:head(g.rotate((0,180,0))))
proxy('C3',B(0,0,22,17.8,26.8,32.5),'pcb',2)
# Paired translucent diffusers with removable LED shoes
def ear(s):
 return M.batch_hull([C(u,0,r-s,h,h+.12,72) for u,r,h in [(0,14,0),(0,13,4),(2,10,15),(4,6,22),(4,3,24)]])
diff=ear(0)-ear(1.35).translate((0,0,-1.35))
diff-=C(0,0,12.2,-1,2)
diff+=ring(0,18,12,0,2)
for k in (-1,1):diff-=C(k*15,0,1.13,-1,4)
shoe=C(0,0,18,-2,0)
for k in (-1,1):
 shoe-=C(k*15,0,1.15,-3,1)
 shoe-=B(0,k*5.5,7,2,-3,1)
printfile('24_ear',diff);printfile('25_shoe',shoe)
for k in [-1,1]:
 def earpose(g):
  return g.rotate((0,0,180 if k<0 else 0)).translate((-22,47*k,139))
 proxy('Ear'+str(k),diff,'warm',1,earpose)
 proxy('Shoe'+str(k),shoe.translate((0,0,-2.5)),'sage',1,earpose)
 for j in [-1,1]:proxy('RGB'+str((k,j)),B(j*4.4,0,5,5,-2.5,.4),'light',1,earpose)
# Body cover, fixed hollow journal and rotating carrier. Body coordinates.
lid=roundend(118,135.6,14,-28,-17,6).rotate((180,0,0)).translate((9,0,0))
lid+=rr(118,135.6,14,-15,18,9,0)
lid-=rr(103.4,133.6,6,-17,24.8,10,0)
# Side access windows, rear vents and frontal service slot
for k in [-1,1]:
 lid-=B(10,k*66,79,9,-18,19)
 lid-=B(34,k*68,56,4,-18,21.7)
 for x in [-32,16,51]:
  y=k*(56 if x==-32 else 61.25)
  lid-=C(x,y,1.78,22,30)+C(x,y,3.3,26,30)
for y in range(-35,36,7):lid-=B(65,y,12,3,-6,10)
lid-=rr(109,128,10,-17,23.8,8,0)
# Conduit for flexible low-voltage cable, exit behind rotating ring
lid-=B(60,0,7.8,114,-16,23)
lid-=B(59,0,4,134,-16,22)
for k in [-1,1]:
 lid-=rr(12,7,3,23,30,31,k*28)
 for x,y,w,d in [(0,14,36,6),(-25,33,22,35),(0,40,23,34)]:
  lid-=B(x,y*k,w,d,24,26.2)
post=C(-22,0,14,28,35)
for y in [-10,10]:post-=C(-22,y,.85,29,36)
for x in [-30,-14]:
 post-=C(x,0,1.05,27,33.5)
 lid-=C(x,0,1.4,24,29)+M.cylinder(1.5,2.8,1.3,64).translate((x,0,24.75))
P('29_spindle',post,'ivory',-5,pose=lambda g:g)
P('26_cowl',lid,'ivory',-5,(180,0,0),lambda g:g)
# slip washer, dry fit only
proxy('Thrust shim',ring(0,21,14.35,28,28.45),'dark',-4,mount)
collar=ring(0,29,14.2,28.45,45)-C(0,0,17.5,34.65,46)
for k in [-1,1]:
 for x in [-12,12]:collar-=C(x,k*20,1.04,36,46)
 collar-=C(10,k*24,1.65,27,47)
 proxy('Pogo'+str(k),C(10,k*24,1.4,28.5,45),'brass',-4,mount)
 proxy('Pad'+str(k),C(10,k*24,1.65,45,47.5),'brass',0,mount)
P('27_collar',collar,'ivory',-4,pose=mount)
cap=C(0,0,16.85,35,38)
for y in [-10,10]:cap-=C(0,y,1.15,34,39)+C(0,y,2.05,36,39)
# Fixed fork holds removable horn tongue on the yaw axis.
for x in [-6,6]:cap+=B(x,0,3,14,38,41.5)
P('28_stop',cap,'sage',-5,pose=mount)
proxy('Tongue',B(0,0,8,13,38.25,42),'steel',-5,mount)
proxy('SG92R',B(0,5,11,23,42,71),'sage',0,mount)
def check(a,b):
 aa=a.bounding_box();bb=b.bounding_box()
 if any(aa[i]>=bb[i+3]-.0001 or bb[i]>=aa[i+3]-.0001 for i in range(3)):return 0
 return max(0,(a^b).volume())
for n,g in parts.items():
 stl(root/'scene'/(n+'.stl'),g)
(root/'scene.json').write_text(json.dumps(meta))
with open(root/'intersections.csv','w') as f:
 w=csv.writer(f);w.writerow(['item','other','mm3'])
 for n,k in itertools.combinations(parts,2):
  v=check(parts[n],parts[k])
  if v>.001:w.writerow([n,k,v])
 for n,g in parts.items():
  for k,h in lower.items():
   v=check(g,h)
   if v>.001:w.writerow([n,k,v])
# No-load bearing-fit gauge. The supplied spindle is the male gauge.
gauge=rr(110,37,4,0,4)
for x,d in [(-36,28.25),(0,28.4),(36,28.55)]:gauge-=C(x,0,d/2,-1,6,96)
printfile('19_sizing',gauge-C(-55,0,1.8,-1,5))
