from design import *
import itertools,math,zipfile,xml.etree.ElementTree as ET
out=Path('stl');out.mkdir(exist_ok=True)
exec(Path('layout.py').read_text())
def emit(n,g,rot=False):
 printfile(n,g,rot)
 src=Path('print')/(n+'.stl')
 q=importmesh(src)
 assert len(q.decompose())==1 and q.status()==md.Error.NoError
 (out/src.name).write_bytes(src.read_bytes())
def old(n):return db[n+'_R'].translate((0,-74.5,0)).mirror((0,1,-1))
F=-18;R=93
inner=old('01_inner')-B(F,0,10.5,12.5,-7,-4.8)
for y in [-4.5,4.5]:
 inner+=ring(F,1.96,.98,-3.66,-2.8,y)
outer=old('02_outer')
for x in [F,R]:
 outer-=C(x,0,2.15,20,26)
# Replace bridge inserts with continuous clamping bolts
bridge=B(46.5,0,14,26,-2,21)
for y in (-8,8):bridge-=C(46.5,y,1.7,-3,22)
tab=B(28,25,30,76,-10,-6)-C(28,0,4,-11,-5)
for x,y in [(21,0),(35,0),(28,7),(28,-7)]:tab-=C(x,y,1.18,-11,-5)
core=importmesh(Path('../../../v3/module/scene/04_front_core.stl')).translate((F,0,0))-C(F,0,19.2,-1,8.5)-C(F,0,10,8,10.8)-C(F,0,4,10,14)
disc=C(F,0,19,4.5,8.5)-C(F,0,2,4,9)
hub=ring(F,8.75,1.51,-.5,4.5)
spin={};body={};rear={}
for j,(dx,dy) in enumerate([(1,0),(0,1),(-1,0),(0,-1)]):
 x,y=F+dx*6.35,dy*6.35
 hub-=C(x,y,1.14,-1,5)
 disc-=C(x,y,1.3,4,9)
 spin['hubbolt'+str(j)]=C(x,y,1.10,.5625,8.5)+C(x,y,2.32,8.5,10.35)
 x,y=F+dx*14.5,dy*14.5
 disc-=C(x,y,1.69,4,9)+C(x,y,5.75/math.sqrt(3),4,7,6)
 core-=C(x,y,1.69,8,21)+C(x,y,2.97,15.9,21)
 spin['rimbolt'+str(j)]=C(x,y,1.5,1.9,15.9)+C(x,y,2.8,15.9,18.9)
 spin['rimnut'+str(j)]=C(x,y,5.5/math.sqrt(3),4.6,7,6)-C(x,y,1.52,4,8)
# 29 mm PCD retains material around hex pockets
spin.update(core=core,tire=old('05_front_tread'),disc=disc,hub=hub,shaft=D(F,0,-4.1,4.9,0))
rear.update(rear=old('06_rear'),trim=old('07_rear_trim'))
body.update(inner=inner,outer=outer,bridge=bridge,tab=tab)
for x,y in [(F,0),(R,0)]:
 def sleeve(a,b):return ring(x,1.99,1.55,a,b)
 def spacer(a,b):return ring(x,2.5,2.05,a,b)
 if x==F:
  body.update(front_tube=sleeve(14,24.85),front_shim=spacer(19,21),
   front_bolt=C(F,0,2.75,11,14)+C(F,0,1.5,14,30),
   front_lock=C(F,0,3.18,25,29,6)-C(F,0,1.55,24,30))
 else:
  body.update(rear_tube=sleeve(-5.9,24.9),rear_in=spacer(-2,0),rear_out=spacer(19,21),rear_mid=spacer(5,14))
for x,y in [(R,0),(46.5,8),(46.5,-8)]:
 tag=str(x)+'_'+str(y)
 body['bolt'+tag]=C(x,y,1.5,-15,25)+C(x,y,2.75,25,28)
 # bridge plate has a 1.2 deep recess
 body['collar'+tag]=ring(x,2.95 if y else 4,1.68,-10,-3.8 if y else -6,y)
 body['lock'+tag]=C(x,y,3.18,-14,-10,6)-C(x,y,1.53,-15,-9)
for j,(x,y) in enumerate([(21,0),(35,0),(28,7),(28,-7)]):
 body['clamp_screw'+str(j)]=C(x,y,1,-14.1,-4.1)+C(x,y,2,-4.1,-2.4)
 body['clamp_nut'+str(j)]=C(x,y,2.35,-12.6,-10,6)-C(x,y,1.05,-13,-9)
for name in ['624_0_14','624_93_0','624_93_14']:body[name]=old(name)
gear=B(F,0,10,12,-13.8,-4.8)+C(F,0,2,-4.8,-4.1)
for y in [-4.5,4.5]:
 gear-=C(F,y,.84,-7,-4)
 body['motorbolt'+str(y)]=C(F,y,.8,-5.8,-2.8)+C(F,y,1.7,-2.8,-1.38)
body.update(gearbox=gear,motor=B(F,0,10,12,-28.8,-13.8),encoder=B(F,0,13,13.6,-37.3,-28.8),plug=B(F,0,11,8,-49,-37.3))
for n,g in [('01_inner',inner),('02_outer',outer),('03_bridge',bridge),('04_core',core),('05_TPU',spin['tire']),('06_rear',rear['rear']),('disc',disc),('vise_tab',tab),('rear_collar',body['collar93_0']),('bridge_collar',body['collar46.5_8'])]:
 emit(n,g,n=='disc')
if __name__=='__main__':
 for n,g in {**body,**spin,**rear}.items():stl(Path('scene')/(n+'.stl'),g)
 groups={**body,**spin,**rear}
 for n in list(groups):
  g=groups.pop(n)
  for k,b in hits(g,groups):print(n,k,b)
