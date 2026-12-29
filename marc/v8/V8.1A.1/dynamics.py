import numpy as np,mujoco as mj,mujoco.rollout as ro,csv,json,sys
from pathlib import Path
np.set_printoptions(precision=3)
N=750; t=np.arange(N)*.004
def build(k,mu):
 head=body='';bars=['',''];acts='';wheels=[0.,0.];mass=moment=load=J=0
 for n,w,x,y,z,src in list(csv.reader(open('mass-study.csv')))[1:]:
  w=float(w)*.001;x=(28-float(x))*.001;y=-float(y)*.001;z=float(z)*.001
  mass+=w;side=n.startswith(('R ','L '));p=n[2:]
  if side and p in ['core','tire','disc','hub','rear','trim']:
   wheels[int(p in ('rear','trim'))]+=w/2;continue
  fixed=(side and not p.startswith(('ST','13_','6804','case','keeper'))) or n.startswith(('Guard','Tie','Retainer'))
  ishead=not fixed and (z>.045 or n=='Neck')
  dims=[.008,.008,.008]
  if n=='S23':dims=[.004,.073,.036]
  if n.startswith(('20_','21_','22_','23_')):dims=[.017,.083,.046]
  if n in ['Tub','Lid']:dims=[.078,.053,.018]
  if n=='Pack':dims=[.029,.016,.008]
  if n=='R ST3215':dims=[.023,.016,.013]
  if side and p in ['inner','outer','08_cover']:dims=[.072,.005,.016]
  if not fixed:
   moment+=9.81*w*x;load+=w;J+=w*(x*x+z*z+(dims[0]**2+dims[2]**2)/3)
  if ishead:x-=.03;z-=.09
  box=f'<geom type="box" size="{dims[0]} {dims[1]} {dims[2]}" mass="{w}" pos="{x} {y} {z}" contype="0" conaffinity="0"/>'
  if ishead:head+=box
  elif fixed:bars[int(y<0)]+=box
  else:body+=box
 print('mass, rotating, static torque, pitch inertia, wheels',mass,load,moment,J,wheels)
 xml=f'<mujoco><compiler angle="radian"/><option timestep="0.004" integrator="implicitfast" cone="elliptic" iterations="12"/><worldbody><geom type="plane" size="2 2 .1" friction=".01" condim="3"/><body name="tub" pos="0 0 .034"><freejoint/>{body}<body name="head" pos=".03 0 .09"><joint name="yaw" axis="0 0 1" damping=".023" range="-.44 .44"/>{head}</body>'
 acts='<position joint="yaw" kp="2" kv=".075" forcerange="-.11 .11"/>'
 def hinge(i):
  nonlocal acts
  acts+=f'<position joint="p{i}" kp="9" kv=".28" forcerange="-.48 .48"/>'
  return f'<joint name="p{i}" axis="0 1 0" range="-.14 .14"/>'
 if k==1:xml+='<body name="frame">'+hinge(0)
 for j,sign in enumerate([1,-1]):
  if k==2:xml+=f'<body name="bar{j}">'+hinge(j)
  xml+=bars[j]
  for i,x in enumerate([.046,-.065]):
   name=f'w{j}{i}'
   xml+=f'<body name="{name}" pos="{x} {.084*sign} 0"><joint axis="0 1 0" name="{name}" damping=".00018" armature=".000015"/><geom type="sphere" size=".034" mass="{wheels[i]}" condim="3" friction="{.82 if not i else mu}" solref=".009 1"/></body>'
   if not i:acts+=f'<velocity joint="{name}" kv=".01592" forcerange="-.065 .065"/>'
  if k==2:xml+='</body>'
 if k==1:xml+='</body>'
 xml+='</body></worldbody><actuator>'+acts+'</actuator></mujoco>'
 m=mj.MjModel.from_xml_string(xml)
 if mu==.25:Path(f'v{k}.xml').write_text(xml)
 assert abs(m.body_mass.sum()-mass)<1e-7
 return m
def run(k,mu,seed=81):
 m=build(k,mu);d=mj.MjData(m);data=[mj.MjData(m) for _ in range(5)]
 # static servo trim to hold body horizontal
 bias=np.zeros(m.nu)
 ids=[i for i in range(m.nu) if m.joint(m.actuator_trnid[i,0]).name.startswith('p')]
 wh=[i for i in range(m.nu) if m.joint(m.actuator_trnid[i,0]).name.startswith('w')]
 for i in range(160):
  d.ctrl[:]=bias;mj.mj_step(m,d)
  bias[ids]+=.006*d.qpos[5]
 ini=np.empty(mj.mj_stateSize(m,mj.mjtState.mjSTATE_FULLPHYSICS));mj.mj_getState(m,d,ini,mj.mjtState.mjSTATE_FULLPHYSICS)
 qi=m.jnt_qposadr[m.actuator_trnid[:,0]];vi=m.jnt_dofadr[m.actuator_trnid[:,0]]
 def sim(p):
  b=len(p)
  env=np.clip(np.minimum(t,2.65-t)/.25,0,1)
  centers=np.linspace(.12,2.53,14)
  B=np.exp(-.5*((t[None,:,None]-centers)/p[:,None,None,-1])**2)
  B/=B.sum(2,keepdims=True)
  v=np.tanh(B@p[:,:-1].reshape(b,14,4))*env[None,:,None]
  u=np.broadcast_to(bias,(b,N,m.nu)).copy()
  u[:,:,0]=.413*v[:,:,2]
  for j,h in enumerate(wh):u[:,:,h]=(v[:,:,0]+(2*j-1)*v[:,:,1])*4.8
  for j,h in enumerate(ids):u[:,:,h]-=.098*v[:,:,3]+((1-2*j)*.011*v[:,:,4] if k==2 else 0)
  state=ro.rollout(m,data,np.tile(ini,(b,1)),u,persistent_pool=True)[0]
  q=state[:,:,1:1+m.nq];dq=state[:,:,1+m.nq:]
  w,x,y,z=q[:,:,3:7].transpose(2,0,1);pitch=np.arcsin(np.clip(2*(w*y-z*x),-1,1));yaw=np.arctan2(2*(w*z+x*y),1-2*(y*y+z*z));roll=np.arctan2(2*(w*x+y*z),1-2*(x*x+y*y))
  X=q[:,:,0];Y=q[:,:,1];neck=q[:,:,7]
  torque=np.minimum(.065,abs(u[:,:,wh]-np.concatenate([np.tile(ini[1+m.nq+vi[wh]],(b,1,1)),dq[:,:-1,vi[wh]]],1))*.01592)
  current=.07+.60*torque/.166713
  servo=np.zeros_like(X);gap=np.zeros_like(X)
  for j,h in enumerate(ids):
   servo=np.maximum(servo,np.minimum(.48,abs(9*(u[:,:,h]-np.column_stack([ini[1+qi[h]]*np.ones(b),q[:,:-1,qi[h]]]))-.28*np.column_stack([ini[1+m.nq+vi[h]]*np.ones(b),dq[:,:-1,vi[h]]]))))
  for j in [0,1]:
   a=pitch+(q[:,:,qi[ids[j%k]]] if k else 0)
   for off in [.046,-.065]:gap=np.maximum(gap,q[:,:,2]-.034+(-1)**j*.084*roll-off*a)
  return q,np.stack([X,Y,yaw,pitch,neck,roll,gap,servo,current[:,:,0],current[:,:,1]],2)
 return sim
