"""Marc 3.2 single-side manual bench study. Millimetres. +Z outboard."""
from pathlib import Path
import manifold3d as md, numpy as np, csv,struct, json,itertools
from collections import Counter
M=md.Manifold
root=Path(__file__).parent
for folder in ('print','scene'): (root/folder).mkdir(exist_ok=True)
seat=13.15
clear=.16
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
  f.write(struct.pack('<80sI',b'Marc 3.2 bench mm',len(t)))
  for normal,vs in zip(cross/norm[:,None],v[t]):f.write(struct.pack('<12fH',*normal,*vs.flatten(),0))
def printfile(n,g,flip=False):
 if flip:g=g.rotate((180,0,0))
 x,y,z,*_=g.bounding_box()
 assert len(g.decompose())==1,n
 stl(root/'print'/(n+'.stl'),g.translate((-x,-y,-z)))
# Wheel plates. Recess the motor and horn fasteners from wheel side.
inner=pill(0,93,15,-6,-2)-C(0,0,2.25,-7,0)-C(28,0,3.25,-7,0)
outer=pill(0,93,16,21,25)-C(0,0,2.07,20,26)
for x,y,r,head,depth in [(0,4.5,.98,1.95,1.65),(0,-4.5,.98,1.95,1.65)]+[(28+i,j,1.17,2.15,2.1) for i,j in [(7,0),(-7,0),(0,7),(0,-7)]]:
 inner=inner-C(x,y,r,-7,0)-C(x,y,head,-2-depth,0)
for x,y,r in [(93,0,2.18),(46.5,8,1.68),(46.5,-8,1.68)]:
 inner-=C(x,y,r,-7,0);outer-=C(x,y,r,20,26)
 if y:inner-=C(x,y,3.15,-7,-3.8)
add('01_inner',inner,'sage',0)
add('02_outer',outer,'ivory',6)
bridge=B(46.5,0,14,26,-2,21)
for y in [-8,8]:
 for z1,z2 in [(-3,5),(14,22)]:bridge-=C(46.5,y,2.04,z1,z2)
add('03_bridge',bridge,'sage',2)
# Wheels 19 mm wide. 5 mm central running strip.
front=C(0,0,29,0,19,144)-D(0,0,-1,20,clear)-C(0,0,seat/2,14,21)
front-=C(0,0,4,10,15)
for a in (0,120,240):front+=B(29,0,3,4,0,19).rotate((0,0,a))
add('04_front_core',front,'ivory',2)
tire=(C(0,0,33.2,0,19,160)+C(0,0,34,7,12,160))-C(0,0,29.05,-1,20,144)
for a in (0,120,240):tire-=B(29,0,3.5,4.5,-1,20).rotate((0,0,a))
add('05_front_tread',tire,'rubber',2)
rear=C(93,0,34,0,19,160)-C(93,0,4,-1,20)
for lo,hi in [(-1,5),(14,20)]:rear-=C(93,0,seat/2,lo,hi)
# recess on outboard wheel, leaving bearing land
rear-=ring(93,27,9,17,21)
add('06_rear',rear,'rubber',2)
add('07_rear_trim',ring(93,26.8,9.2,17,18.8),'ivory',3)
# Smooth overlapping cap, printed outside down. Inner pads land on plate.
cap=pill(0,93,20,29.5,31.5)+(pill(0,93,20,23,29.5)-pill(0,93,17,22,30))
for x in [12,28,65,80]:cap+=B(x,0,7,20,25.25,29.5)
add('08_cover',cap,'ivory',8,True,True)
# Stationary servo mounting coupon. Four accessory holes for clamping to a fixture.
servo=B(40.5,0,57,48,-9,-6.8)-C(28,0,10.4,-10,-5)
for x,y in itertools.product([36.3,57.0],[-10.25,10.25]):servo-=C(x,y,1.18,-10,-5)+C(x,y,2.2,-7.9,-6)
for x,y in itertools.product([18,63],[-19,19]):servo-=C(x,y,1.75,-10,-5)
add('09_servo_template',servo,'sage',-2)
# Bench hardware volumes. Threads omitted.
def h(n,g,col='steel',layer=4):add(n,g,col,layer,False)
for x,lo in [(0,14),(93,0),(93,14)]:
 h('624_%s_%s'%(x,lo),ring(x,6.5,2,lo,lo+5),'steel',1 if lo==0 else 4)
for x,lo in [(0,19.25),(93,-2),(93,19),(93,5)]:
 h('shim_%s_%s'%(x,lo),ring(x,2.95,2.05,lo,lo+(9 if lo==5 else 1.75 if x==0 else 2)),'brass',4 if lo>0 else 1)
# outboard pin has 1.75 mm outer face pad under removable cover
h('pin_pad',C(0,0,4,27,29.5),'dark',7)
h('front_pin',C(0,0,2,13,25,96)+C(0,0,3.5,25,27),'steel',7)
for x,y,r,head in [(93,0,2,3.6),(46.5,8,1.5,2.8),(46.5,-8,1.5,2.8)]:
 h('bolt_%s_%s'%(x,y),C(x,y,r,-15 if x==93 else 17,25,96)+C(x,y,head,25,27.6),'steel',7)
 if x!=93:
  h('reverse_'+str(y),C(x,y,1.5,-3.8,2.2)+C(x,y,2.8,-5.6,-3.8),'steel',-1)
  for z in (-2,16):h('insert_'+str(y)+'_'+str(z),ring(x,2,1.51,z,z+5,y),'brass',2)
  continue
 h('nut_%s_%s'%(x,y),C(x,y,head+.4,-6-r*2,-6,6)-C(x,y,r,-12,-5,96),'steel',-1)
h('motor',B(0,0,10,12,-38.5,-15),'steel',-3)
h('gearbox',B(0,0,10,12,-15,-6)+C(0,0,2,-6,-5.3)+D(0,0,-5.3,4,0),'brass',-3)
h('encoder_envelope',B(0,0,13,13.6,-39,-38.5),'pcb',-3)
h('ST3215',B(40.5,0,45.22,24.72,-41,-9),'dark',-4)
h('horn',C(28,0,9.6,-9,-6),'steel',-2)
for i,(x,y) in enumerate([(21,0),(35,0),(28,7),(28,-7),(0,4.5),(0,-4.5)]):
 r,z=(2,-4.1) if i<4 else (1.8,-3.65)
 h('head'+str(i),C(x,y,r,z,z+(1.7 if i<4 else 1.5)),'steel',1)
# Fit ladder: left to right small, nominal and generous. Notches mark small end.
coupon=B(24,0,70,32,0,6)-C(-11,0,2,-1,7)
for i in range(3):
 x=24*i
 coupon=coupon-C(x,5,(13.05+.10*i)/2,1,7)-C(x,5,4,-1,7)-D(x,-9,-1,7,.08+.08*i)
printfile('00_fit',coupon)
with open(root/'sizes.csv','w') as f:
 w=csv.writer(f);w.writerow(['part','x_mm','y_mm','z_mm','solid_cm3'])
 for n,g in parts.items():
  stl(root/'scene'/(n+'.stl'),g)
  if meta[n][2]:
   printfile(n,g,meta[n][3])
   bbox=np.array(g.bounding_box());w.writerow([n,*(bbox[3:]-bbox[:3]),round(g.volume()/1000,3)])
(root/'scene.json').write_text(json.dumps(meta,indent=1))
def overlaps(a,b):
 bb=a.bounding_box();cc=b.bounding_box()
 if any(bb[i]>=cc[i+3] or cc[i]>=bb[i+3] for i in range(3)):return 0
 return (a^b).volume()
with open(root/'interference.csv','w') as f:
 w=csv.writer(f);w.writerow(['part1','part2','overlap_mm3'])
 for n,k in itertools.combinations(parts,2):
  v=overlaps(parts[n],parts[k])
  if v>1e-4:print(n,k,round(v,2));w.writerow([n,k,v])

fixed=['09_servo_template','ST3215']
with open(root/'sweep.csv','w') as f:
 w=csv.writer(f);w.writerow(['deg','part','stationary','intersection_mm3'])
 for angle in range(-7,33):
  for n,g in parts.items():
   if n in fixed:continue
   a=g.translate((-28,0,0)).rotate((0,0,angle)).translate((28,0,0))
   for k in fixed:
    v=overlaps(a,parts[k])
    if v>.0001:w.writerow([angle,n,k,v])
