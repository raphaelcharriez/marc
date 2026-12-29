import sys,csv,json
from pathlib import Path
from math import *
import numpy as np,mujoco as mj
exec(Path('../v4/mechanical/drive.py').read_text().split('with open(\'drive.csv')[0].replace('../../v3/rise','../v3/rise'))
motors={5142:(100,1.7,.67,29.95),5140:(150,1.3,.67,29.95),5138:(220,.94,.67,29.95),5192:(220,2,1.5,32.45)}
m=make(46,21,shift=20)
wheel=[m.joint(s+'drive').dofadr[0] for s in 'LR']
def bell(t,c,w):return exp(-((t-c)/w)**2)
def target(t):
 return (20*bell(t,.72,.32)-21*bell(t,1.43,.34)+11*bell(t,2.02,.23),
 -6*bell(t,.47,.23)+3.3*bell(t,.91,.17)-5*bell(t,1.37,.2)+3*bell(t,1.71,.16)+3.6*bell(t,2.25,.18),
 -.043*bell(t,.99,.5)+.027*bell(t,1.98,.4))
def angles(d):return degrees(atan2(d.xmat[1,3],d.xmat[1,0])),degrees(atan2(-d.xmat[1,6],d.xmat[1,0]))
def run(p,mu=.25,model=5142,V=5,lag=1,trace=None,task='dance',split=0,poses=None):
 rpm,kg,amps,_=motors[model];stall=kg*.0980665;om=rpm*pi/30
 for s in 'LR':m.geom_friction[m.body(s+'rear').geomadr[0],0]=mu
 d=mj.MjData(m);bias=.019
 for i in range(60):
  d.ctrl[2:]=bias;mj.mj_step(m,d,nstep=5);bias-=.055*d.qpos[7]
 x0,y0=d.qpos[:2];hist=[[0.,0.,bias,bias]]*lag;stats=[];loss=0
 if poses is not None:
  neutral=mj.MjData(m);mj.mj_forward(m,neutral)
  basis=np.diag([-1.,-1.,1.])
 for i in range(160):
  t=i*.02
  yaw,pitch=angles(d);x,y=d.qpos[:2]-[x0,y0]
  r,h,goal=target(t)
  if task=='dance':
   rf,hf,gf=target(t+p[0]);_,hf,_=target(t+p[1])
   angle=clamp(p[2]*radians(rf-yaw)-p[3]*d.qvel[5]+p[4]*radians(rf-r),-3,3)
   speed=clamp(p[5]*(gf-x)-p[6]*d.qvel[0]+p[7]*(gf-goal),-.23,.23)
   tilt=clamp(p[8]*hf+p[9]*(hf-pitch),-8,4.2)
  else:
   angle=0 if task!='spin' else 1.5*min(1,t/.3,max(0,(2.4-t)/.25))
   speed=.32*min(1,t/.5,max(0,(2.4-t)/.35)) if task=='dash' else 0
   tilt=0
  vel=d.qvel[wheel];out=[]
  for j,sign in enumerate([-1,1]):
   want=(speed+sign*.084*angle)/.034
   u=want/om+.095*(want-vel[j])+.10*sign*(angle-d.qvel[5])
   out.append(clamp(u,-V/6,V/6))
  hist.append(out+[bias-radians(tilt+split*min(1,t)),bias-radians(tilt-split*min(1,t))])
  l,rr,al,ar=hist.pop(0)
  demand=stall*(np.array([l,rr])-vel/om)
  torque=np.clip(demand,-min(.052,stall*.32),min(.052,stall*.32))
  d.ctrl[:2]=torque;d.ctrl[2:]=[al,ar]
  mj.mj_step(m,d,nstep=10)
  if poses is not None and i%2==0:
   frame={}
   for j in range(1,8):
    R=basis@d.xmat[j].reshape(3,3)@basis
    offset=np.array([7.,0.,-34.])
    shift=offset+1000*basis@d.xpos[j]-R@(offset+1000*basis@neutral.xpos[j])
    frame[m.body(j).name]=np.column_stack([R,shift]).tolist()+[[0,0,0,1]]
   poses.append(frame)
  gaps=[max(0,d.xpos[j,2]*1000-34) for j in (3,4,6,7)]
  lift=max(abs(d.actuator_force[2:]))
  roll=degrees(asin(clamp(d.xmat[1,7],-1,1)))
  loss+=((r-yaw)/14)**2+((h-pitch)/4)**2+((goal-x)/.04)**2+(y/.04)**2+.05*sum((torque/.052)**2)+10*max(gaps)**2+max(0,pitch-4.5)**2+max(0,-9-pitch)**2
  stats.append([yaw,pitch,x,y,max(gaps),lift,max(abs(torque)),d.qvel[0],d.qvel[5],roll])
  if trace is not None:trace.append([t,yaw,pitch,x,y,*gaps,lift,*torque,*d.qpos[7:13],r,h,goal])
 a=np.array(stats);loss=loss/160+(yaw/8)**2+(x/.025)**2+(y/.025)**2
 return [float(loss) if task=="dance" else "",*map(float,[min(a[:,0]),max(a[:,0]),min(a[:,1]),max(a[:,1]),max(a[:,4]),max(a[:,5]),max(a[:,6]),1000*max(abs(a[:,2])),1000*hypot(x,y),a[65:110,7].mean(),a[65:110,8].mean(),max(abs(a[:,9]))])]
def clamp(x,l,h):return min(h,max(l,x))
titles='loss yawMin yawMax pitchMin pitchMax wheelGap_mm lift_Nm drive_Nm travel_mm end_mm meanV meanYawRate absRoll'.split()
def table(name,keys,rows):
 with open(name+'.csv','w') as f:
  w=csv.writer(f);w.writerow(keys);w.writerows(rows)
if __name__=='__main__':
 rng=np.random.default_rng(121);base=np.array([.04,.02,4,.12,1,3,.15,1,.75,.08])
 mean=base.copy();std=np.array([.05,.04,2,.12,1,2,.13,1,.22,.1])
 log=[];top=base
 for gen in range(10):
  trials=rng.normal(mean,std,(14,10)).clip([0,0,1,0,0,1,0,0,.3,0],[.2,.14,13,.55,6,12,.6,7,1.4,.5])
  trials[0]=top
  cases=[(rng.uniform(.14,.24),rng.integers(0,2)),(rng.uniform(.25,.4),rng.integers(1,3))]
  scores=np.array([np.mean([run(p,mu,lag=int(l))[0] for mu,l in cases]) for p in trials])
  elite=trials[np.argsort(scores)[:4]];top=elite[0].copy()
  mean=.8*elite.mean(0)+.2*mean;std=.8*elite.std(0)+.14*std
  log.append([gen,min(scores),np.mean(scores)]);print(log[-1],flush=True)
 table('learning',['generation','best_loss','mean_loss'],log)
 json.dump(top.tolist(),open('policy.json','w'))
 rows=[]
 for name,p in [('baseline',base),('learned',top)]:
  for mu in [.13,.2,.25,.31,.38,.43]:
   for lag in [0,1,2]:
    for v in [4.75,5.05]:rows.append([name,mu,lag,v,*run(p,mu,V=v,lag=lag)])
 table('validation',['policy','friction','lag_steps','volts']+titles,rows)
 trace=[];print('nominal',run(top,trace=trace))
 table('dance','time yaw pitch x y LFgap LRgap RFgap RRgap liftNm LNm RNm Lbar Ldrive Lidler Rbar Rdrive Ridler targetYaw targetPitch targetX'.split(),trace)
 table('asymmetry',['opposed_deg']+titles,[[a,*run(top,task='split',split=a)] for a in [0,.5,1,2,3,4,5]])
 table('motors',['part','task','mu','rpm6','stall_kgcm6','stall_A6','unitUSD']+titles,[[id,task,mu,*motors[id],*run(top,mu,id,task=task)] for id in motors for task in ['spin','dash','dance'] for mu in [.15,.25,.4]])
