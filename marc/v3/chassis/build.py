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
wheel=root.parent/'module'
old=json.loads((wheel/'scene.json').read_text())
move={}
for n,(col,*_) in old.items():
 if n in ['09_servo_template','ST3215','horn']:continue
 move[n]=importmesh(wheel/'scene'/(n+'.stl'))
# Rotating stack. The two lands contact only the inner race.
def pattern(g):
 for dx,y in [(7,0),(-7,0),(0,7),(0,-7)]:
  g-=C(28+dx,y,1.18,-20,0)
 return g-C(28,0,3.35,-20,0)
move['11_boss']=pattern(C(28,0,9.94,-15,-8,128)+C(28,0,11.35,-8,-6,128))
move['12_backer']=pattern(C(28,0,11.35,-16,-15,128))
move['horn']=C(28,0,9.6,-19,-16)
fixed={}
fixed['6804']=C(28,0,16,-15,-8,128)-C(28,0,10,-16,-7,128)
fixed['ST3215']=B(40.5,0,45.22,24.72,-51,-19)
fixed['servo_tail']=C(28,0,9.6,-53.25,-51)
# Bolt-on support with rear race stop and two servo ears. Flat inboard face.
def outline(a,b):
 return (C(28,0,20.4,a,b)+B(36.5,0,47,42,a,b)).hull()
case=outline(-19,-8)-C(28,0,13.8,-20,-7,128)-C(28,0,16.08,-15,-7,128)
keeper=outline(-8,-6.65)-C(28,0,13.85,-9,-6,128)
# Relieve rear extension under moving bridge heads. Aft fixing pair goes into servo.
for y in [-10.25,10.25]:
 case-=C(57,y,1.2,-21,-7)+C(57,y,2.35,-16.6,-7)
 keeper-=C(57,y,2.45,-9,-6)
for x,y in [(12.5,9.3),(12.5,-9.3),(46,0),(40,15),(41,-14)]:
 case-=C(x,y,.85,-14,-7)
 keeper-=C(x,y,1.18,-9,-6)+M.cylinder(1.2,1.05,2.25,64).translate((x,y,-7.8))
# Axial holes from top and bottom into the support. M3 thread-former pilot.
for x in (16,51):
 for t in (-1,1):
  case-=C(0,0,1.25,15.6 if t==1 else 12.1,23).rotate((-90*t,0,0)).translate((x,0,-13.25))
case-=B(30,-27.5,100,20,-22,0)
keeper-=B(30,-27.5,100,20,-22,0)
fixed['10_carrier']=case;fixed['13_keeper']=keeper
def side(n,g,col,group,pr=False,flip=False):
 if pr:
  if n in ['10_carrier','13_keeper']:
   printfile(n+'_L',g,flip)
   printfile(n+'_R',g.mirror((0,1,0)),flip)
  else:printfile(n,g,flip)
 for k in [1,-1]:
  add(n+('_R' if k==1 else '_L'),world(g,k),col,group,False)
for n,g in move.items():
 side(n,g,old[n][0] if n in old else ('steel' if n=='horn' else 'ivory'),3 if n!='horn' else 2,n[:2] in ['11','12'],n=='11_boss')
for n,g in fixed.items():
 side(n,g,dict(ST3215='dark',servo_tail='steel',**{'6804':'steel','10_carrier':'sage','13_keeper':'ivory'})[n],2 if n in ['6804','13_keeper'] else 1,n in ['10_carrier','13_keeper'])
# frame, battery cassette and service deck
def plate(a,b):
 return (B(10,0,102,124,a,b)+B(10,0,90,133,a,b)).hull()
def slot(x,y,r,L,a,b):
 return pill(x-L/2,x+L/2,r,a,b).translate((0,y,0))
top=plate(21,24.4);bottom=plate(-21,-18)
# Lower rails must meet the bracket faces at +/-21; raise bracket bottom contact by moving plate down.
bottom=bottom.translate((0,0,-3))
for k in [-1,1]:
 for x in (16,51,-32):
  y=k*(61.25 if x>0 else 56)
  for_top=C(x,y,1.7,20,26)+M.cylinder(1.65,1.62,3.27,64).translate((x,y,22.8))
  top-=for_top
  bottom-=C(x,y,1.7,-25,-20)+M.cylinder(1.65,3.27,1.62,64).translate((x,y,-24.1))
 bottom-=B(-3,k*54,30,46,-25,-20)+B(12,k*39,8,18,-25,-20)
 # motor flex and harness tie slots
 for x in [-8,6]:
  top-=slot(x,k*40,3.2,4,20,26)
 for y in [25,53]:
  top-=slot(-3,k*y,1.45,7,20,26)
 post=B(-32,k*56,11,11,-17.5,21)
 post-=C(-32,k*56,1.25,10,22)+C(-32,k*56,1.25,-19,-7)
 add('16_post'+str(k),post,'sage',0,False)
 if k==1:printfile('16_post',post.rotate((0,90,0)))
# hatch in bottom rail. tray is removable downward. Through-bolts land on rails.
bottom-=B(0,0,70,40,-25,-20)
hatch=B(0,0,83,46,-26.5,-24)
for x in (-37.8,37.8):
 for y in (-15,15):
  hatch-=C(x,y,1.38,-28,-23)+M.cylinder(1.3,2.6,1.3,64).translate((x,y,-26.55))
  bottom-=C(x,y,1.38,-25,-20)
hatch+=B(0,0,69,39,-24,-18.8)
hatch+=B(0,0,69,39,-18.8,-10)-B(0,0,66,34,-20,-8)
hatch-=B(-33,0,5,16,-18,-8)
for x in (-20,20):
 for y in (-17.9,17.9):
  hatch-=B(x,y,9,3,-28,-9)
 hatch-=B(x,0,9,38,-26.6,-25.2)
hatch=hatch.translate((0,0,3.5))
bottom=bottom.translate((0,0,3.5))
add('17_cassette',hatch,'ivory',-2)
add('pack',B(0,0,65,32,-15.3,9.7),'blue',-1,False)
# underside board seats: cable ties through paired slots, supported on integral pads
for name,x,y,l,w,h in [('S3',0,0,52.3,22.7,7.2),('IMU',-25,33,22.7,25.6,4.6),('DRV',-25,-33,22,17,6)]:
 for dx in (-l*.26,l*.26):
  top+=B(x+dx,y,4,w-4,18.5,21.1)
  for dy in [-1,1]:top-=B(x+dx,y+dy*(w/2+2),3.8,1.9,20,25)
 add(name,B(x,y,l,w,18.5-h,18.5),'pcb',4,False)
for k in [-1,1]:
 for x in (31,44):
  top-=slot(x,k*28,2.8,4,20,26)
top-=C(-33,9,3.5,20,26)
add('14_deck',top,'ivory',5,True,True)
add('15_rails',bottom,'sage',0)
# dimensional calibration coupons
coupon=B(0,0,117,39,0,3)
for x,d in [(-39,32.06),(0,32.16),(39,32.26)]:coupon-=C(x,0,d/2,-1,4,128)
printfile('00_bores',coupon-C(-58,0,1.3,-1,4))
printfile('00_plugs',B(0,0,77,23,0,2)+C(-26,0,9.89,2,6,128)+C(0,0,9.94,2,6,128)+C(26,0,9.99,2,6,128)-C(-38,0,1,-1,3))
def check(a,b):
 aa=a.bounding_box();bb=b.bounding_box()
 if any(aa[i]>=bb[i+3]-.0001 or bb[i]>=aa[i+3]-.0001 for i in range(3)):return 0
 return max(0,(a^b).volume())
with open(root/'overlaps.csv','w') as f:
 w=csv.writer(f);w.writerow(['A','B','mm3'])
 for n,k in itertools.combinations(parts,2):
  v=check(parts[n],parts[k])
  if v>.001:w.writerow([n,k,round(v,4)])
for n,g in parts.items():
 if meta[n][2]:printfile(n,g,meta[n][3])
 stl(root/'scene'/(n+'.stl'),g)
(root/'scene.json').write_text(json.dumps(meta))
with open(root/'sweep.csv','w') as f:
 w=csv.writer(f);w.writerow(['angle','moving','fixed','mm3'])
 stationary={n:parts[n] for n in parts if n[:-2] not in move}
 for a in range(-7,33):
  for n,g in move.items():
   p=g.translate((-28,0,0)).rotate((0,0,a)).translate((28,0,0))
   for side in [1,-1]:
    obj=world(p,side)
    for k,h in stationary.items():
     v=check(obj,h)
     if v>.001:w.writerow([a,n+'_'+str(side),k,round(v,4)])
with open(root/'removal.csv','w') as f:
 w=csv.writer(f);w.writerow(['travel_mm','moving','fixed','mm3'])
 for a in range(0,81):
  for name in ('pack','17_cassette'):
   obj=parts[name].translate((0,0,-a))
   for k,h in parts.items():
    if k in ('pack','17_cassette'):continue
    v=check(obj,h)
    if v>.001:w.writerow([a,name,k,round(v,4)])
data=np.loadtxt(root.parent/'rise'/'motion.csv',delimiter=',',skiprows=1)
stats=[]
for n,g in parts.items():
 if n.endswith('_L') or n.removesuffix('_R') in move:continue
 v=g.to_mesh().vert_properties[:,:3].astype(float)
 z=min(1000*r[20]+np.min(v[:,2]*np.cos(r[2])+(v[:,0]-7)*np.sin(r[2])) for r in data)
 stats.append([n,z])
print('mass solid cm3',[(n,round(g.volume()/1000)) for n,g in parts.items() if meta[n][2]])

with open(root/'floor.csv','w') as f:
 w=csv.writer(f);w.writerow(['fixed_part','min_floor_gap_mm']);w.writerows(stats)
print(len(parts),len(move),len(stationary))
