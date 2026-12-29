import numpy as np,mujoco as mj,mujoco.rollout as ro,csv,json,sys
from pathlib import Path
np.set_printoptions(precision=3)
N=750; t=np.arange(N)*.004
def build(k,mu):
 rows=list(csv.reader(open('mass.csv')))[1:]
 head=body=bars='';acts=''
 for i,(n,w,x,z,r,s) in enumerate(rows):
  if int(s) not in [0,1+int(k>0)] or i in (7,8):continue
  if k==1 and i==19:w=56
  x=(46-float(x))*.001;z=(float(z)-34)*.001
  def box(x,y,z,scale,size):
   return f'<geom type="box" size="{size}" mass="{float(w)*scale*.001}" pos="{x} {y} {z}" contype="0" conaffinity="0"/>'
  if i<2:head+=box(x-.030,0,z-.09,1,'.008 .074 .038' if not i else '.035 .080 .043')
  elif r=='1':body+=box(x,0,z,1,'.058 .047 .018' if i==5 else '.023 .026 .012')
  else:bars+=box(x,'SIDE',z,.5,'.05 .01 .017' if i==6 else '.016 .01 .012')
 xml=f'<mujoco><compiler angle="radian"/><option timestep="0.004" integrator="implicitfast" cone="elliptic" iterations="12"/><worldbody><geom type="plane" size="2 2 .1" friction=".01" condim="3"/><body name="tub" pos="0 0 .034"><freejoint/>{body}<body name="head" pos=".03 0 .09"><joint name="yaw" axis="0 0 1" damping=".023" range="-.44 .44"/>{head}</body>'
 acts='<position joint="yaw" kp="2" kv=".075" forcerange="-.11 .11"/>'
 def hinge(i):
  nonlocal acts
  acts+=f'<position joint="p{i}" kp="9" kv=".28" forcerange="-.48 .48"/>'
  return f'<joint name="p{i}" axis="0 1 0" range="-.14 .14"/>'
 if k==1:xml+='<body name="frame">'+hinge(0)
 for j,sign in enumerate([1,-1]):
  if k==2:xml+=f'<body name="bar{j}">'+hinge(j)
  xml+=bars.replace('SIDE',str(.060*sign))
  for i,x in enumerate([.046,-.065]):
   name=f'w{j}{i}'
   xml+=f'<body name="{name}" pos="{x} {.084*sign} 0"><joint axis="0 1 0" name="{name}" damping=".00018" armature=".000015"/><geom type="sphere" size=".034" mass="{.034 if i==0 else .022}" condim="3" friction="{.82 if not i else mu}" solref=".009 1"/></body>'
   if not i:acts+=f'<velocity joint="{name}" kv=".01592" forcerange="-.065 .065"/>'
  if k==2:xml+='</body>'
 if k==1:xml+='</body>'
 xml+='</body></worldbody><actuator>'+acts+'</actuator></mujoco>'
 m=mj.MjModel.from_xml_string(xml)
 if mu==.25:Path(f'v{k}.xml').write_text(xml)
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
  b=len(p);freq=np.array([2.65, .67,1.15])[np.arange(b)%3]
  phase=t[None,:]*freq[:,None]*2*np.pi
  env=np.minimum(1,np.maximum(0,np.minimum(t,2.7-t)*3))
  basis=np.stack([np.sin(phase),np.cos(phase),np.sin(phase*.5),np.cos(phase*.5),np.sin(phase*2),np.cos(phase*2)],2)
  v=np.tanh(basis@p.reshape(b,6,3+k))*env[None,:,None]
  u=np.broadcast_to(bias,(b,N,m.nu)).copy()
  u[:,:,0]=.413*v[:,:,2]
  for j,h in enumerate(wh):u[:,:,h]=(v[:,:,0]+(2*j-1)*v[:,:,1])*4.8
  for j,h in enumerate(ids):u[:,:,h]-=.098*v[:,:,3]+((1-2*j)*.011*v[:,:,4] if k==2 else 0)
  state=ro.rollout(m,data,np.tile(ini,(b,1)),u,persistent_pool=True)[0]
  q=state[:,:,1:1+m.nq];dq=state[:,:,1+m.nq:]
  w,x,y,z=q[:,:,3:7].transpose(2,0,1);pitch=np.arcsin(np.clip(2*(w*y-z*x),-1,1));yaw=np.arctan2(2*(w*z+x*y),1-2*(y*y+z*z));roll=np.arctan2(2*(w*x+y*z),1-2*(x*x+y*y))
  X=q[:,:,0];Y=q[:,:,1];neck=q[:,:,7]
  torque=np.minimum(.065,abs(u[:,:,wh]-dq[:,:,vi[wh]])*.01592)
  current=.07+.60*torque/.166713
  servo=np.zeros_like(X);gap=np.zeros_like(X)
  for j,h in enumerate(ids):
   servo=np.maximum(servo,np.minimum(.48,abs(9*(u[:,:,h]-np.column_stack([ini[1+qi[h]]*np.ones(b),q[:,:-1,qi[h]]]))-.28*np.column_stack([ini[1+m.nq+vi[h]]*np.ones(b),dq[:,:-1,vi[h]]]))))
  for j in [0,1]:
   a=pitch+(q[:,:,qi[ids[j%k]]] if k else 0)
   for off in [.046,-.065]:gap=np.maximum(gap,q[:,:,2]-.034+(-1)**j*.084*roll-off*a)
  def amp(r,n=1):return abs((r*np.exp(1j*phase*n)).mean(1))*2
  def mx(r):return abs(r).max(1)
  def span(r):return np.ptp(r,axis=1)
  # attitude and travel features, no reference action trajectories
  a=amp(pitch);h=amp(neck);r=amp(yaw);sh=amp(X)
  scores=np.array([50*a+6*h+52*sh+4*r,42*sh+7*r+3*amp(neck-yaw)+15*a,8*amp(neck-yaw)+10*r+26*a+20*amp(X,.5)])
  cost=24*np.hypot(X[:,-1],Y[:,-1])+3*abs(yaw[:,-1])+90*np.maximum(0,mx(X)-.125)+500*mx(gap)+8*mx(roll)+9*np.maximum(0,mx(pitch)-.12)+12*np.maximum(0,current.mean((1,2))-.17)+28*np.maximum(0,mx(servo)-.38)+.24*(v*v).mean((1,2))
  score=scores[np.arange(b)%3,np.arange(b)]-cost
  metrics=np.stack([score,span(pitch)*57.296,span(yaw)*57.296,span(neck)*57.296,span(X)*1000,np.hypot(X[:,-1],Y[:,-1])*1000,mx(gap)*1000,mx(servo),current.mean((1,2)),current.max((1,2)),mx(roll)*57.296],1)
  return metrics,q,qi,ids
 if mu!=.25 or seed==0:return sim
 rng=np.random.default_rng(seed+k);p=np.zeros((3,6*(3+k)));best=p.copy();top=np.full(3,-1e3);history=[]
 for it in range(17):
  noise=rng.normal(size=(8,*p.shape));noise=np.concatenate([noise,-noise])
  trial=p+noise*(.46-.020*it)
  batch=np.concatenate([p,trial.reshape(-1,p.shape[1])])
  scores=sim(batch)[0][:,0].reshape(-1,3)
  history.append(scores[0].tolist())
  for j in range(3):
   l=scores[:,j].argmax()
   if scores[l,j]>top[j]:top[j]=scores[l,j];best[j]=batch[l*3+j]
  adv=(scores[1:]-scores[1:].mean(0))/(scores[1:].std(0)+1e-8)
  p+=.49*(adv[:,:,None]*noise).mean(0)
 print(k,m.body_mass.sum(),top,history[-1],flush=True)
 np.savez(f'policy{k}_{seed}.npz',best=best,history=history)
 return sim
if __name__=='__main__':
 for seed in [81,871,3031]:
  for k in range(3):
   run(k,.25,seed)
