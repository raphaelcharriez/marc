from model import *
# M3 & M2 thread trials: cut threads in undersized printed pilots.
def X(y,z,r,a,b):return C(-z,y,r,a,b).rotate((0,90,0))
def Y(x,z,r,a,b):return axial(x,z,r,a,b)
def merge(a,b):return a+b
hardware={}
def add(n,a):hardware[n]=a
# stepped passive axle. Replace inherited four-hole sandwich.
del g['L 12_backer']
g['L inner']=(g['L inner']+Y(28,0,10.4,-72.5,-68.5))-Y(28,0,3.35,-74,-67)
g['L 11_boss']=(Y(28,0,3.17,-72.1,-68)+Y(28,0,11.2,-68.5,-66.5)+Y(28,0,9.91,-66.6,-59.65))-Y(28,0,1.7,-73,-58)
g['A8 Retainer']=Y(28,0,10.8,-59.5,-55.5)-Y(28,0,1.7,-60,-54)
add('Passive M3x22',Y(28,0,1.5,-72.5,-50.5)+Y(28,0,2.75,-75.5,-72.5))
add('Passive nyloc',C(28,0,3.2,-55.5,-51.5,6).rotate((-90,0,0))-Y(28,0,1.51,-56,-50))
g['A8 Pack']=g['A8 Pack'].translate((0,5,0))
t=g['A8 Tub'];l=g['A8 Lid']
for n in ['A8 Shelf bracket -1','A8 Shelf bracket 1']:del g[n]
# Integral cradle and power bay. Bridged end ledges capture dummy pack.
t+=g.pop('A8 Cradle').translate((0,5,0))+B(40,-20,63,36,-18.4,-16.8)
t+=g.pop('A8 Power bay')+B(86,0,27,90,-18.5,-15.7)
for y in [-24,18]:
 # slots to lace an insulating band across each module before inserting it
 for x in [73.25,98.75]:t-=B(x,y,3,7,-12,-9)
t+=B(86,-4,26,2,-15,13)
for y in [-41,1]:
 t+=C(40,y,3.7,-17.9,3)
 t-=C(40,y,1.28,-6,4)
 add('pack '+str(y),C(40,y,1.5,-5,5)+C(40,y,2.75,5,8))
g['Pack bridge']=B(40,-20,12,50,3,5)
for y in [-41,1]:g['Pack bridge']-=C(40,y,1.72,2,6)
# shelf & lid
s=B(34,0,76,89,14,16)
for side in [-1,1]:
 for x in [5,68]:
  y=side*49
  t+=C(x,y,3.85,-15.5,17.6)+B(x,side*51,7,4,14.5,17.6)
  t-=C(x,y,1.28,6,19)
  l+=C(x,y,3.8,17.6,25.1)
  l-=C(x,y,1.72,17,29)+C(x,y,3.2,23.6,31)
  add('lid '+str((x,y)),C(x,y,1.5,9.6,23.6)+C(x,y,2.75,23.6,26.6))
  y=side*40
  t+=B(x,side*44.5,7.6,16,6,14)
  t-=C(x,y,1.28,6.5,15)
  s-=C(x,y,1.72,13,17)
  add('shelf '+str((x,y)),C(x,y,1.5,8,16)+C(x,y,2.75,16,19))
# electronics tape landing areas and strain relief
for x,y in [(59,0),(7,1),(33,0),(62,-23),(27,24),(10,-4)]:
 for a in [-3,3]:s-=B(x+a,y,2,4,13,17)
for x,y,w,h in [(68,-20,10,12),(68,22,10,12),(0,6,10,6),(30,-40,12,10),(46,41,10,8)]:s-=B(x,y,w,h,13,17)
for n in list(g):
 if n.startswith(('A8 Feather','A8 Driver','A8 IMU')):g[n]=g[n].translate((0,0,1))
g['A8 Shelf']=s
# spindle anchorage, bearing clearance and rear cable feed
l+=C(-2,0,14,24,28)
for x in [-10,6]:
 l-=C(x,0,1.2,23,29)
 add('neck '+str(x),C(x,0,1,24,32)+C(x,0,2,22.4,24))
 g['29_spindle']=(g['29_spindle']+C(x,0,2.3,28,34))-C(x,0,.85,27,33.5)
for y in [-10,10]:
 g['29_spindle']-=C(-2,y,.85,29,36)
 add('stop '+str(y),C(-2,y,1,30,36)+C(-2,y,1.95,36,37.5))
l-=B(34,0,8,13,21,30)
for y in [-10,10]:l-=B(34,y,4,2,21,30)
g['A8 Lid']=l;g['A8 Tub']=t
# align collar and frame holes
for y in [-20,20]:
 for x in [-14,10]:
  g['22_frame']-=C(x,y,1.21,44,50)
  g['27_collar']-=C(x,y,.86,35.6,46)
# hand clearance behind phone and wire exit
g['22_frame']-=B(15.7,0,7,14,49,56)
# reference foam strips behind the handset
for sign in [-1,1]:
 for h in [52.4,131.6]:
  y=40*sign
  g['20_bezel']-=X(y,h,.86,-35.7,-27)
  add('bridge '+str((y,h)),X(y,h,1,-32,-26)+X(y,h,1.95,-26,-24.4))
 for h in [75,109]:
  y=79*sign
  g['20_bezel']=(g['20_bezel']+B(-26.7,y,7,10,h-3.5,h+3.5))-X(y,h,.87,-32,-20)
  g['22_frame']-=X(y,h,1.22,-23,-16)
  add('face '+str((y,h)),X(y,h,1,-26,-18)+X(y,h,1.95,-18,-16.4))
 for h in [84,100]:
  y=80*sign
  g['22_frame']-=X(y,h,.86,10,19)
  g['23_back']-=X(y,h,1.22,17,31)
# Match battery screw lengths to M3 x 10
# Re-open pilots after shelf lug union.
for sign in [-1,1]:
 for x in [5,68]:g['A8 Tub']-=C(x,49*sign,1.28,6,19)
 for y in [79*sign]:
  for h in [75,109]:g['20_bezel']=(g['20_bezel']+X(y,h,2.6,-31,-22))-X(y,h,.86,-32,-21)
 for h in [84,100]:
  y=80*sign
  g['22_frame']=(g['22_frame']+X(y,h,3.4,10,18))-X(y,h,.86,10.4,19)
  del g['BackScrew'+str((sign,(h-92)//8))]
  add('rear '+str((y,h)),X(y,h,1,12,28)+X(y,h,1.95,28,29.6))
 for x in [-14,10]:
  y=20*sign
  g['27_collar']=(g['27_collar']+C(x,y,2.3,36,45))-C(x,y,.86,36,46)
  add('collar '+str((x,y)),C(x,y,1,39.5,47.5)+C(x,y,1.95,47.5,49.1))
# Bridging strip across power proxies, ends retained on dedicated posts
p=B(86,-1,9,93,17,19)
for y in [-45,42]:
 g['A8 Tub']+=C(86,y,2.8,-16,17)
 g['A8 Tub']-=C(86,y,.86,9.6,18)
 p-=C(86,y,1.24,16,20)
 add('bay '+str(y),C(86,y,1,11,19)+C(86,y,1.95,19,20.6))
g['Bay bridge']=p
for n in list(g):
 if n.startswith('A8 Feather'):g[n]=g[n].translate((13,2,0))
g['A8 Feather']=B(36,-21,52.3,22.7,17,18)
g['A8 Feather chip']=B(36,-21,10,10,18,24.2)
# Dedicated cable exit through rear cover lower edge
g['23_back']-=B(20,0,8,14,49,56)
g['A8 Shelf']-=B(70,6,9,8,13,17)
g['A8 Tub']-=B(70,-20,4,8,-10,-3)
g['23_back']-=B(30,0,18,14,48,57)
for i in [-1,1]:g['Shoe'+str(i)]-=B(-2,i*41.5,6,4,133,138)
# 8.4. Bearings seat on a 0.95 mm radial ledge. All axle hardware stays M3.
changed=['shim','29_spindle','A8 Lid','A8 Shelf']
for side in ['R ','L ']:
 def orient(v):return v if side=='R ' else v.mirror((0,1,0))
 def edit(n,a):
  g[side+n]=a;changed.append(side+n)
 def tube(x,a,b,r,h):return orient(Y(x,0,r,a,b)-Y(x,0,h,a-1,b+1))
 for n in ['front_tube','rear_tube','624_0_14','624_93_0','624_93_14']:del g[side+n]
 for x,n,a,b in [(-18,'core',85.3,93.5),(93,'rear',74.5,93.5)]:
  v=g[side+n]+tube(x,a+.01,b-.01,6.78,3.95)
  v-=orient(Y(x,0,5.05,89.5,94))
  if x==93:v-=orient(Y(x,0,5.05,74,78.5))
  edit(n,v)
 for n,x in [('inner',93),('outer',93),('outer',-18)]:
  lo=68.5 if n=='inner' else 95.5
  edit(n,g[side+n]+tube(x,lo,lo+4,2.4,1.67))
 for n,x,a,b in [('623 front',-18,89.5,93.5),('623 outer',93,89.5,93.5),('623 inner',93,74.5,78.5)]:
  edit(n,tube(x,a,b,5,1.5))
 for n,x,a,b in [('front_head',-18,88.5,89.5),('front_shim',-18,93.5,95.5),('rear_in',93,72.5,74.5),('rear_mid',93,78.5,89.5),('rear_out',93,93.5,95.5)]:
  edit(n,tube(x,a,b,2.3,1.64))
# Recess stationary shim and distribute its load with a stepped spindle.
g['shim']=ring(-2,17.5,12.5,26.5,27)
g['A8 Lid']+=C(-2,0,18.5,24.8,28)
g['A8 Lid']-=C(-2,0,17.8,26.5,30)
g['29_spindle']+=C(-2,0,12.25,26.55,28.1)+C(-2,0,13.95,27,28.45)
for x in [-10,6]:
 g['A8 Lid']-=C(x,0,1.2,23,29)
 g['29_spindle']-=C(x,0,.85,26,33.4)
# Sliding strap anchors. Heads sit outside the board. Use thin straps.
s=g['A8 Shelf']+B(34,-21,55,30,14,16)
for y in [-34.5,-7.5]:
 for x in [21,49]:s-=B(x,y,23,2,13,17)
g['A8 Shelf']=s
for n in list(g):
 if n.startswith('A8 Feather'):del g[n]
g['A8 S3 Zero']=B(35,-21,23.5,18,17,18.6)
g['A8 Zero clearance']=B(35,-21,23.5,18,18.6,23.5)
changed+=['A8 S3 Zero','A8 Zero clearance']
g['A8 Shelf']+=B(30,-36.75,13,2.5,14,16)
