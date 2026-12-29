"""Compare a fixed setpoint with one calibrated via static wheel loads."""
from trials import *
m=make(28,21);con=linear(m,radians(30))
def gap(m):
 d=mj.MjData(m);mj.mj_forward(m,d);return d.xpos[3,0]-d.subtree_com[1,0]
g0=gap(m)
with open(root/'paired.csv','w') as f:
 w=csv.writer(f);w.writerow('seed corrected gap_mm estimated_mm delay peakrpm err_deg travel_mm landing_speed contact passed'.split())
 for seed in range(350,450):
  rng=np.random.default_rng(seed)
  m=make(28,21)
  m.geom_friction[:,0]=rng.uniform(.45,.85)
  for s in 'LR':m.geom_friction[m.body(s+'rear').geomadr[0],0]=rng.uniform(.16,.35)
  m.body_ipos[1,0]+=rng.uniform(-.003,.003)
  m.body_mass[1]*=rng.uniform(.95,1.05)
  mj.mj_setConst(m,mj.MjData(m))
  lim=rng.uniform(.038,.06);delay=int(rng.integers(0,3));impact=rng.uniform(-.45,.45)
  actual=gap(m);est=actual+rng.uniform(-.0005,.0005)
  for corrected in (0,1):
   ref,act,K,_=con
   new=ref.copy()
   if corrected:new[1]+=atan((est-g0)/.044)
   c=(new,act,K,None)
   l=cycle(m,c,**params,delay=delay,lim=lim,impact=impact)
   r=score(l,con)
   w.writerow([seed,corrected,actual*1000,est*1000,delay,r[4],r[1],r[3],r[7],r[5],r[0]])
