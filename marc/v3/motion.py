from study import *
import sys
sys.path.insert(0,str(D.parent/'v2/wheels'))
from bench import build,trial,ET,mj,np,vec
def model(offset,articulated=False):
 xml=ET.fromstring(build('stock_ridge'))
 body=xml.find(".//body[@name='body']")
 for o in list(body.findall('geom')):body.remove(o)
 # SI +X forward, +Y left
 def block(parent,f,l,u,sizes,m):
  ET.SubElement(parent,'geom',type='box',pos=vec(f/1000,l/1000,u/1000),size=vec(*(s/2000 for s in sizes)),mass=str(m/1000))
 block(body,3,0,0,(112,132,44),229)
 # Restore mass centre to pivot for agreement with the weighing model
 body.findall('geom')[-1].set('pos','0 0 0')
 block(body,14+offset,0,82,(76,176,94),164)
 block(body,44.6+offset,0,82,(7.6,146.3,70.9),168)
 for side,k in [('L',1),('R',-1)]:
  m=body
  if articulated:
   m=ET.SubElement(body,'body',name=side+'bar')
   ET.SubElement(m,'joint',name=side+'raise',axis='0 1 0',damping='.02',armature='.0004')
   for end in ['front','rear']:
    child=body.find(f"body[@name='{side}{end}']");body.remove(child);m.append(child)
   ET.SubElement(xml.find('actuator'),'position',joint=side+'raise',kp='6',kv='.15',forcerange='-.45 .45')
  block(m,-9.5,k*103,0,(151,12,40),70)
  for n,(x,y,z),(w,d,h),g,c,j in items:
   if j!=side and (k==-1 or j in ['L','R']):continue
   if g==0:continue
   if j=='head':z+=82;y-=14+offset
   block(m if j==side else body,-y,-x,z,(d,w,h),g)
 for side in 'LR':xml.find(f".//body[@name='{side}rear']/geom").set('priority','1')
 s=ET.tostring(xml,encoding='unicode')
 (D/('lift.xml' if articulated else 'ground.xml')).write_text(s)
 return mj.MjModel.from_xml_string(s)
with open(D/'steering.csv','w') as f:
 w=csv.writer(f);w.writerow('offset rearMu v targetYaw meanV meanYaw minYaw maxYaw'.split())
 for off in [0,15]:
  m=model(off)
  d=mj.MjData(m);mj.mj_forward(m,d)
  print(m.body_subtreemass[0],d.subtree_com[0])
  for mu in [.08,.15,.25,.4]:
   for v,yaw in [(0,.8),(.12,.65),(.2,0)]:
    arr=np.array([trial(m,s,v,yaw,'pi',1e-6,mu) for s in range(80,86)])
    w.writerow([off,mu,v,yaw,*arr.mean(0)[1:3],arr[:,2].min(),arr[:,2].max()])
m=model(15,True);d=mj.MjData(m)
with open(D/'lift.csv','w') as f:
 w=csv.writer(f);w.writerow('seconds commandDeg actualBarDeg chassisPitchDeg rearGapMM bodyContact'.split())
 for i in range(800):
  t=i*.002;cmd=min(30,30*t)
  d.ctrl[2:]=radians(cmd)
  mj.mj_step(m,d)
  if i%10==0:
   w.writerow([t,cmd,degrees(d.joint('Lraise').qpos[0]),degrees(atan2(-d.xmat[1,6],d.xmat[1,0])),d.body('Lrear').xpos[2]*1000-34, int(any(1 in m.geom_bodyid[c.geom] for c in d.contact))])
