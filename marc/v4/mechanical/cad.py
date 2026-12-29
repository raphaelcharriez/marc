from pathlib import Path
import csv,math
v=Path('../../v3')
src=(v/'head/build.py').read_text()
exec(src[:src.index('base=root.parent')])
exec(src[src.index('def rr('):src.index('def head(')])
exec(src[src.index('def roundend'):src.index('def xyhole')])
exec(src[src.index('lid=roundend'):src.index('post=C(')].replace('[-30,-14]','[-10,6]'))
printfile('26_cowl',lid,True)
def read(f,n):return importmesh(v/f/'scene'/(n+'.stl'))
def h(n):return read('head',n).translate((20,0,0))
def put(n,g,rot=(0,0,0)):
 printfile(n,g.rotate(rot));parts[n]=g
# Aperture on negative Y end opposite rear camera cluster
plug=B(-33.35,-90.16,8,34,86,98)
bezel=h('20_bezel')-B(-33.35,-84,10,24,85,99)
put('20_bezel',bezel,(0,-90,0))
frame=h('22_frame')
for k in [-1,1]:frame-=C(8,k*24,2.15,43,50)
put('22_frame',frame,(0,-90,0))
exec(src[src.index('back=roundend'):src.index('# radio pads')])
put('23_back',back.rotate((0,180,0)).rotate((90,0,0)).rotate((0,0,90)).translate((-2,0,92)),(0,90,0))
post=C(-2,0,12.43,28,35.55)
for k in [-1,1]:
 post-=C(-2,10*k,.85,29,37)+C(-2+8*k,0,1.05,26,34)
put('29_spindle',post)
collar=ring(-2,29,18.58,28.45,45)+ring(-2,19,17.5,35.45,45)
for k in [-1,1]:
 for x in [-14,10]:collar-=C(x,k*20,1.04,36,46)
 collar-=C(8,k*24,2.15,36,46)+M.cylinder(10,2.05,2.05,64,center=True).rotate((90,0,0)).translate((8,k*28,38.5))
collar-=C(-2,0,20,36.5,46)
put('27_collar',collar,(180,0,0))
stop=h('28_stop')-C(-2,0,18,32,35.55)
stop+=ring(-2,19.55,15,36.85,38)
put('28_stop',stop)
bearing=ring(-2,18.5,12.5,28.45,35.45)
shim=ring(-2,14,12.6,28,28.45)
# Local wheel coordinates, front centre shifted 18 mm forward
code=(v/'module/build.py').read_text()
def add(n,g,*args):put(n,g,(180,0,0) if n=='08_cover' else (0,0,0))
exec(code[code.index('inner=pill'):code.index('bridge=B')].replace('pill(0,','pill(-18,').replace('C(0,0','C(-18,0').replace('(0,4.5','(-18,4.5').replace('(0,-4.5','(-18,-4.5'))
exec(code[code.index('cap=pill'):code.index('# Stationary')].replace('pill(0,','pill(-18,').replace('[12,28','[-6,28'))
core=read('module','04_front_core')-C(0,0,19.2,-1,8.5)
flange=C(0,0,19,5,8.5)-C(0,0,1.8,4,10)
for a in range(0,360,90):
 x,y=16*math.cos(math.radians(a)),16*math.sin(math.radians(a))
 core-=C(x,y,1.45,8,20)+C(x,y,2.65,16,21)
 flange-=C(x,y,1.45,4,10)
put('04_front_core',core)
put('Hub_transfer_blank',flange)
put('USB_gauge',B(0,0,8,34,0,12))
put('Bearing_coupon',ring(0,22,18.58,0,7))
put('Shaft_coupon',C(0,0,12.43,0,7))
fixed={p.stem:importmesh(p) for p in (v/'chassis/scene').glob('*.stl') if not p.stem.endswith(('_L','_R')) and p.stem!='pack'}
fixed['cowl']=lid
for k in [-1,1]:fixed['bay'+str(k)]=B(3.5,k*35,26,24,-7.5,7.5)
with open('fit.csv','w') as f:
 w=csv.writer(f);w.writerow(['test','angle','moving','fixed','overlap_mm3'])
 def check(t,a,n,g,items):
  for m,b in items.items():
   vol=(g^b).volume()
   if vol>.001:w.writerow([t,a,n,m,round(vol,4)])
 for k in [-1,1]:
  check('bay',0,str(k),fixed['bay'+str(k)],{**{n:g for n,g in fixed.items() if not n.startswith('bay')},**{n:read('chassis',n) for n in ['ST3215_R','ST3215_L','servo_tail_L','servo_tail_R','10_carrier_R','10_carrier_L']}})
 check('plug',0,'gauge',plug,{'bezel':bezel,'frame':frame,'phone':h('S23'),'bridge':h('Bridge-1')})
 for n,g in [('bearing',bearing),('shim',shim),('stop',stop)]:
  check('neck',0,n,g,{'post':post,'collar':collar,'cowl':lid})
 for a in range(-25,26):
  for n,g in [('frame',frame),('collar',collar),('servo',h('SG92R'))]:
   check('yaw',a,n,g.translate((2,0,0)).rotate((0,0,a)).translate((-2,0,0)),{'post':post,'stop':stop,'bearing':bearing,'cowl':lid})
 for k in [-1,1]:
  side='R' if k==1 else 'L'
  for a in range(-6,7):
   for n in ['motor','gearbox','encoder_envelope','05_front_tread']:
    g=read('chassis',n+'_'+side).translate((-46,0,0)).rotate((0,a,0)).translate((28,0,0))
    check('pitch',a,n+side,g,fixed)
for p in Path('print').glob('*.stl'):
 g=importmesh(p);assert g.volume()>0 and g.status()==md.Error.NoError,p
# Build a separate static scene, keep original files untouched.
scene={}
for p in (v/'chassis/scene').glob('*.stl'):
 n=p.stem
 if n=='pack':continue
 g=importmesh(p)
 if n.endswith(('_L','_R')):
  name=n[:-2]
  if name in ['01_inner','02_outer','08_cover','04_front_core']:
   g=parts[name].mirror((0,1,-1)).translate((0,74.5,0))
   if n.endswith('_L'):g=g.mirror((0,1,0))
  if name.startswith(('04_','05_','624_0','shim_0','pin_pad','front_pin','motor','gearbox','encoder','head4','head5')):g=g.translate((-18,0,0))
 if n=='14_deck':g=importmesh(v/'integration/Deck36.stl').rotate((180,0,0)).translate((0,0,24.4))
 if n=='S3':g=g.translate((0,0,1.5))
 scene[n]=g
for p in (v/'head/scene').glob('*.stl'):
 n=p.stem
 if n.startswith(('Pogo','Pad','C3','Thrust')):continue
 scene[n]=parts.get(n,h(n))
scene.update({'26_cowl':lid,'6805':bearing,'shim':shim})
for k in [-1,1]:
 for n,g in [('hub',ring(0,8.75,1.5,0,5)),('insert',flange)]:
  g=g.mirror((0,1,-1)).translate((-18,74.5,0))
  scene[n+str(k)]=g if k==1 else g.mirror((0,1,0))
for n,g in scene.items():stl(Path('scene')/(n+'.stl'),g)
with open('static.csv','w') as f:
 w=csv.writer(f);w.writerow(['A','B','mm3'])
 for (n,g),(m,b) in itertools.combinations(scene.items(),2):
  lo,hi=np.array(g.bounding_box()).reshape(2,3);l,r=np.array(b.bounding_box()).reshape(2,3)
  if np.any(lo>=r-.0001) or np.any(l>=hi-.0001):continue
  vol=(g^b).volume()
  if vol>.001:w.writerow([n,m,round(vol,4)])
with open('flex.csv','w') as f:
 w=csv.writer(f);w.writerow(['side','yaw_deg','path_mm','collisions'])
 for k in [-1,1]:
  for a in range(-25,26):
   def turn(x,y,z):
    t=math.radians(a)
    return (-2+(x+2)*math.cos(t)-k*y*math.sin(t),(x+2)*math.sin(t)+k*y*math.cos(t),z)
   pts=[(31,k*28,17),(31,k*28,32),(30,k*39,35),turn(8,33,38.5),turn(8,24,38.5),turn(8,24,50)]
   balls=[M.sphere(1.25,12).translate(p) for p in pts]
   g=M.batch_boolean([(i+j).hull() for i,j in zip(balls,balls[1:])],md.OpType.Add)
   hits=[]
   for n,b in [('deck',scene['14_deck']),('lid',lid),('frame',frame),('collar',collar),('stop',stop)]:
    if n in ('frame','collar'):b=b.translate((2,0,0)).rotate((0,0,a)).translate((-2,0,0))
    if (g^b).volume()>.001:hits.append(n)
   w.writerow([k,a,round(sum(math.dist(i,j) for i,j in zip(pts,pts[1:])),2),' '.join(hits)])
