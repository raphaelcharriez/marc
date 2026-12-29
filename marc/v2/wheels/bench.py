"""Marc V2 fixed-down bars. SI units, +X forward, +Y left."""
import csv, math, numpy as np, mujoco as mj
from pathlib import Path
from xml.etree import ElementTree as ET
out=Path(__file__).parent
def vec(*args):return ' '.join(str(i) for i in args)
def build(kind,step=.002):
 x=ET.parse(out/'../../v1/engineering/ground.xml')
 for cover in x.findall(".//body[@name='body']/geom[@type='box']"):
  pos=cover.get('pos','').split()
  if pos and abs(float(pos[1]))==.101:cover.set('pos',vec(pos[0],math.copysign(.103,float(pos[1])),0))
 x.find('option').set('timestep',str(step))
 # Floor-only contacts. Effective friction identical across tread types.
 x.find('default/geom').attrib.update(contype='2',conaffinity='1')
 x.find('worldbody/geom').attrib.update(contype='1',conaffinity='2')
 for k,side in enumerate('LR'):
  for name in ['front','rear']:
   b=x.find(f".//body[@name='{side}{name}']")
   g=b.find('geom')
   if name=='front' and ('crown' in kind or 'ridge' in kind):
    if 'ridge' in kind:
     g.attrib.update(size='.034 .0025')
     for sy in [-1,1]:
      ET.SubElement(b,'geom',type='cylinder',pos=vec(0,sy*.006,0),size='.0332 .0035',euler='90 0 0')
    else:g.attrib.update(type='sphere',size='.034')
    ET.SubElement(b,'inertial',pos='0 0 0',mass='.045',diaginertia='.00001436 .00002601 .00001436')
   if name=='rear' and 'omni' in kind:
    g.attrib.update(size='.024 .0095',mass='.0254')
    for j in range(28):
     a=math.pi*(j+k*.5)/14
     co,si=math.cos(a),math.sin(a)
     r=ET.SubElement(b,'body',name=f'{side}roller{j}',pos=vec(.0296*si,(-1)**j*.0048,-.0296*co))
     ET.SubElement(r,'joint',axis=vec(co,0,si),damping='0.000001',armature='1e-8')
     ET.SubElement(r,'inertial',pos='0 0 0',mass='.0007',diaginertia='1e-8 1e-8 1e-8')
     for u in [-.003,0,.003]:
      ET.SubElement(r,'geom',type='sphere',pos=vec(u*co,0,u*si),size=str(.034-math.hypot(.0296,u)))
 return ET.tostring(x.getroot(),encoding='unicode')
def trial(m,seed,v,w,ctrl,drag,rear=None):
 rng=np.random.default_rng(seed);mu=rng.uniform(.38,.85);cap=rng.uniform(.035,.06,2)
 m.geom_friction[:,0]=mu
 if rear is not None:
  for side in "LR":m.geom_friction[m.body(side+"rear").geomadr[0],0]=rear
 m.dof_damping[6:][m.dof_damping[6:]<.0001]=drag
 d=mj.MjData(m);ii=[m.joint(s+'drive').dofadr[0] for s in 'LR']
 sign=np.array([-1,1]);g=v+sign*.084*w
 log=[];integral=np.zeros(2)
 dt=.02 if ctrl=='v1' else .004
 for i in range(round(2/dt)):
  ramp=min(1,(i+1)*dt/.4)
  err=g*ramp-.034*d.qvel[ii];we=w*ramp-d.qvel[5]
  if ctrl=='v1':u=.197257*err+.018218*g*ramp+.005188*sign*we
  else:
   integral=np.clip(integral+dt*(err+.065*sign*we)*1.7,-.025,.025)
   u=.21*err+.009*g*ramp+.024*sign*we+integral
  d.ctrl[:]=np.clip(u,-cap,cap)
  mj.mj_step(m,d,nstep=round(dt/m.opt.timestep))
  vel=d.xmat[1].reshape(3,3).T@d.qvel[:3]
  log.append([vel[0],d.qvel[5],max(abs(d.ctrl)),d.qpos[2],vel[1]+.046*d.qvel[5]])
 a=np.array(log)[-round(.8/dt):]
 return [mu,*a[:,:2].mean(0),np.mean(abs(a[:,1]-w)),a[:,2].max(),np.ptp(a[:,3])*1000,np.mean(abs(a[:,4]))]
if __name__=='__main__':
 with (out/'runs.csv').open('w') as f:
  wr=csv.writer(f);wr.writerow('design control drag step seed v w mu vx yaw yawMAE peakNm heaveMM frontSlip'.split())
  for kind in ['stock','stock_ridge','omni','omni_ridge','omni_crown']:
   xml=build(kind);(out/(kind+'.xml')).write_text(xml)
   m=mj.MjModel.from_xml_string(xml)
   for ctrl,drag,dt in [('v1',1e-6,.002),('pi',1e-6,.002)]+([('pi',6e-6,.002),('pi',1e-6,.001)] if 'omni' in kind else []):
    m.opt.timestep=dt
    for v,w in [(.2,0),(.12,.65),(0,-.8),(0,.8)]:
     res=np.array([trial(m,s,v,w,ctrl,drag) for s in range(80,86)])
     for s,r in enumerate(res):wr.writerow([kind,ctrl,drag,dt,s+80,v,w,*r])
     print(kind,ctrl,drag,dt,v,w,res.mean(0).round(4),flush=True)
