"""Marc ground mode, SI units. +X forward, +Y left. Bars locked down."""
from pathlib import Path
import numpy as np, mujoco as mj, csv
root=Path(__file__).parent
xml="""<mujoco model="Marc grounded">
<option timestep=".002" cone="elliptic"/>
<default><geom friction=".65 .002 .0001" condim="4" solref=".006 1"/></default>
<worldbody><geom type="plane" size="2 2 .1"/>
<body name="body" pos="0 0 .034"><freejoint/>
<geom type="box" size=".05 .061 .021" mass=".60"/>
<geom name="phoneShell" pos=".014 0 .082" type="box" size=".038 .088 .046" mass=".35"/>
"""
for side,k in [('L',1),('R',-1)]:
 xml+=f'<geom type="box" pos="-.0095 {k*.101} 0" size=".072 .006 .018" mass=".07"/>'
 for name,x in [('front',.046),('rear',-.065)]:
  xml+=f'''<body name="{side}{name}" pos="{x} {k*.084} 0">
  <joint axis="0 1 0" damping=".0003"/>
  <geom type="cylinder" size=".034 .0095" euler="90 0 0" mass=".045"/>
  </body>'''
xml+='</body></worldbody>'
for side in 'LR':
 xml=xml.replace('<joint axis=',f'<joint name="{side}drive" axis=',1).replace('<joint axis=',f'<joint name="{side}idler" axis=',1)
xml+='<actuator>'+''.join(f'<motor joint="{s}drive" ctrlrange="-.06 .06"/>' for s in 'LR')+'</actuator></mujoco>'
(root/'ground.xml').write_text(xml)
m=mj.MjModel.from_xml_string(xml)
def trial(p,seed,v,w,slide=False,boost=1):
 rng=np.random.default_rng(seed)
 m.geom_friction[:,0]=rng.uniform(.38,.85)
 for side in "LR":
  g=m.body(side+"rear").geomadr[0]
  m.geom_priority[g]=1
  if slide:m.geom_friction[g,0]=.035
 cap=rng.uniform(.035,.06,2)*boost; m.actuator_ctrlrange[:]=np.array([-.06,.06])*boost
 d=mj.MjData(m)
 goal=np.array([v-.084*w,v+.084*w])
 loss=0; speed=[]; yaw=[]
 for i in range(75):
  t=min(1,(i+1)/20)
  err=goal*t-.034*d.qvel[[6,8]]
  u=p[0]*err+p[1]*goal*t+p[2]*np.array([-1,1])*(w*t-d.qvel[5])
  d.ctrl[:]=np.clip(u,-cap,cap)
  mj.mj_step(m,d,nstep=10)
  vx=d.xmat[1].reshape(3,3)[:,0]@d.qvel[:3]
  loss+=abs(vx-v*t)+.1*abs(d.qvel[5]-w*t)+.08*np.linalg.norm(d.ctrl)
  speed.append(vx);yaw.append(d.qvel[5])
 return loss/75,np.mean(speed[-25:]),np.mean(yaw[-25:])
if __name__=='__main__':
 rng=np.random.default_rng(4)
 mean=np.array([.14,.025,.015]);sd=np.array([.08,.02,.02])
 baseline=mean.copy()
 for gen in range(4):
  candidates=np.maximum(0,rng.normal(mean,sd,(8,3)))
  scores=[sum(trial(p,s,v,w)[0] for s,v,w in [(1,.2,0),(2,.12,.65),(3,0,-.8)]) for p in candidates]
  elite=candidates[np.argsort(scores)[:3]]
  mean=elite.mean(0);sd=elite.std(0)+.001
 np.savetxt(root/'gains.txt',mean)
 with (root/'evaluation.csv').open('w') as f:
  out=csv.writer(f);out.writerow(['policy','seed','target_m_s','target_rad_s','cost','actual_m_s','actual_rad_s'])
  for label,p in [('baseline',baseline),('search',mean),('slippery_rear_proxy',mean)]:
   for s in range(40,46):
    for v,w in [(.20,0),(.12,.65),(0,-.8)]:
     out.writerow([label,s,v,w,*trial(p,s,v,w,label=="slippery_rear_proxy")])
 with (root/'sweep.csv').open('w') as f:
  out=csv.writer(f);out.writerow(['rear_slide','torque_scale','mean_yaw_rad_s'])
  for slide in [False,True]:
   for boost in [1,2,4]:
    out.writerow([slide,boost,np.mean([trial(mean*boost,s,0,-.8,slide,boost)[2] for s in range(40,46)])])
