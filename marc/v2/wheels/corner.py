"""Closed-loop quarter turn, unseen seeds. Gyro integration, no absolute heading input."""
import csv, numpy as np
from bench import mj,out,build
with (out/'corners.csv').open('w') as f:
 wr=csv.writer(f);wr.writerow('design seed degrees mu finalDeg errorDeg frontAxleDriftMM finalRate'.split())
 for kind in ('stock','omni_ridge'):
  m=mj.MjModel.from_xml_string(build(kind))
  idx=[m.joint(s+'drive').dofadr[0] for s in 'LR']
  for seed in range(130,136):
   for direction in (-1,1):
    rng=np.random.default_rng(seed);mu=rng.uniform(.38,.85);cap=rng.uniform(.035,.06,2)
    m.geom_friction[:,0]=mu
    d=mj.MjData(m);est=0;integ=np.zeros(2);sign=np.array([-1,1])
    for i in range(875):
     est+=d.qvel[5]*.004
     w=np.clip(3.5*(direction*np.pi/2-est),-.8,.8)*min(1,(i+1)/100)
     goal=sign*.084*w;err=goal-.034*d.qvel[idx];we=w-d.qvel[5]
     integ=np.clip(integ+.004*(err+.065*sign*we)*1.7,-.025,.025)
     d.ctrl[:]=np.clip(.21*err+.009*goal+.024*sign*we+integ,-cap,cap)
     mj.mj_step(m,d,nstep=2)
    mj.mj_forward(m,d)
    R=d.xmat[1].reshape(3,3)
    deg=np.degrees(np.arctan2(R[1,0],R[0,0]))
    drift=np.linalg.norm(d.qpos[:2]+.046*(R[:2,0]-[1,0]))*1000
    wr.writerow([kind,seed,90*direction,mu,deg,abs(deg-90*direction),drift,d.qvel[5]])
