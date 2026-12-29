from evaluate import *
params=dict(pre=4,rt=.36,down=.32,brake=.09)
def run(a,o,tag,seeds=()):
 m=make(a,o,save=tag=='selected')
 con=linear(m,radians(30));d=mj.MjData(m);mj.mj_forward(m,d)
 front=100*(1-(d.xpos[3,0]-d.subtree_com[1,0])*1000/(a+65))
 l=cycle(m,con,**params)
 if tag=='selected':
  np.savetxt(root/'motion.csv',l,delimiter=',',header='t,roll_m,pitch,arm,roll_speed,omega,arm_rate,front_x,rear_L,rear_R,peak_wheel_rate,lift_torque,lift_rate,contact,tau,command,front_L,front_R,x,y,z,qw,qx,qy,qz,armL,wheelL,idlerL,armR,wheelR,idlerR',comments='')
  print('nominal',score(l,con),l[:,3].min(),l[:,3].max())
  np.savetxt(root/'gains.csv',np.c_[con[2],con[1]],delimiter=',')
 results=[]
 for seed in seeds:
  rng=np.random.default_rng(seed)
  m=make(a,o)
  mu=rng.uniform(.45,.85);m.geom_friction[:,0]=mu
  for s in 'LR':m.geom_friction[m.body(s+'rear').geomadr[0],0]=rng.uniform(.16,.35)
  dx=rng.uniform(-.003,.003);m.body_ipos[1,0]+=dx
  m.body_mass[1]*=rng.uniform(.95,1.05)
  mj.mj_setConst(m,mj.MjData(m))
  lim=rng.uniform(.038,.06);delay=int(rng.integers(0,3));impact=rng.uniform(-.45,.45)
  test=cycle(m,con,**params,delay=delay,lim=lim,impact=impact)
  results.append([seed,mu,dx,lim,delay,impact,*score(test,con)])
 return [a,o,front,degrees(con[0][1]),*score(l,con)],results
if __name__=='__main__':
 fields='pass err_deg clearance_mm travel_mm rpm contact landed_mm touchdown_mps lift_deg_s torque_Nm max_pitch'.split()
 with open(root/'sweep.csv','w') as f:
  w=csv.writer(f);w.writerow(['arm','aft','front_pct','lean',*fields])
  for a in [46,36,32,30,28,26]:
   for o in [0,12,17,19,20,21,22,23,24]:
    row,_=run(a,o,'search');w.writerow(row)
 row,results=run(28,21,'selected',range(120))
 with open(root/'stress.csv','w') as f:
  w=csv.writer(f);w.writerow(['seed','mu','shift_m','cap','delay_ticks','push_N',*fields]);w.writerows(results)
 print(row,sum(r[6] for r in results))
