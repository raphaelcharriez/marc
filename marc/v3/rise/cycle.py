from ctrl import *
import csv
def cycle(m,con,pre=4,rt=.36,down=.45,lim=.052,brake=0,delay=0,impact=0,verbose=False):
 ref,act,K,_=con
 d=mj.MjData(m);hist=[];log=[];fault=False
 for j in range(-125,850):
  t=j*.004;x=state(d);hist.append(x)
  z=hist[max(0,len(hist)-1-delay)]
  h=min(1,max(0,t/rt))
  q=-radians(pre)
  cmd=q+(act[1]-q)*h
  u=act-K@(z-ref)
  tau=u[0]
  if t<0:cmd=q*min(1,(j+125)/80);tau=-z[3]*.15
  if 1.2<=t<1.26:d.xfrc_applied[1,0]=impact
  else:d.xfrc_applied[1,0]=0
  if t>=2:
   H=min(1,(t-2)/down)
   cmd=act[1]*(1-H)+H*.025
   tau+=brake*H
   if H==1 or d.xpos[4,2]<.035:tau=-.15*z[3]
  vel=d.qvel[[7,10]]
  d.ctrl[:2]=np.clip(.167*(np.clip(vel/10.47+tau/.167,-1,1)-vel/10.47),-lim,lim)
  d.ctrl[2:]=cmd
  mj.mj_step(m,d,nstep=2)
  # only floor contacts with wheels allowed
  if any(max(m.geom_bodyid[c.geom]) not in [3,4,6,7] for c in d.contact):fault=True
  log.append([t,*x,d.xpos[3,0],d.xpos[4,2]-.034,d.xpos[7,2]-.034,max(abs(vel)),max(abs(d.actuator_force[2:])),max(abs(d.qvel[[6,9]])),float(fault),d.ctrl[0],cmd,d.xpos[3,2]-.034,d.xpos[6,2]-.034,*d.qpos])
  if abs(x[1])>.85:break
 return np.array(log)
def metrics(log,con):
 t,pos,theta,bar,speed,w,b,front,rear,right,rpm,tau,rate,fault=log[:,:14].T
 hold=(t>1.5)&(t<2)
 if not hold.any():return [0]*9
 return np.round([min(rear[hold])*1000,max(abs(theta[hold]-con[0][1]))*57.3,max(rpm)*9.55,max(rate)*57.3,max(tau),max(abs(front-front[0]))*1000,fault[-1],theta[-1]*57.3,rear[-1]*1000],3)
if __name__=='__main__':
 m=make(28,22);con=linear(m,radians(30))
 for brake in [0,.06,.12,.18]:
  l=cycle(m,con,brake=brake)
  print(brake,metrics(l,con))
  if brake==0:
   for row in l[625:790:10]:print(row[[0,2,3,4,8,14]].round(3))
