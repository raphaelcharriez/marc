from ctrl import *
def drive(m,d,tau,cmd,lim=.06):
 vel=d.qvel[[7,10]]
 d.ctrl[:2]=np.clip(.167*(np.clip(vel/10.47+tau/.167,-1,1)-vel/10.47),-lim,lim)
 d.ctrl[2:]=cmd
 mj.mj_step(m,d,nstep=2)
def go(m,con,pre,rt,shift=0,verbose=False):
 ref,act,K,_=con
 d=mj.MjData(m)
 for j in range(-125,400):
  x=state(d)
  h=min(1,max(0,j*.004/rt))
  q=-radians(pre)
  cmd=q+(act[1]-q)*h
  u=act-K@(x-ref)
  tau=u[0]+shift*(1-h)
  if j<0:cmd=q*min(1,(j+125)/80);tau=-x[3]*.15
  drive(m,d,tau,cmd)
  if verbose and j%12==0:print(j,(x*np.array([1000,57.3,57.3,100,1,1])).round(2),round(d.ctrl[0],3),round((d.xpos[4,2]-.034)*1e3,1))
  if abs(x[1])>1:return 0
 return int(abs(x[1]-ref[1])<.03)
if __name__=='__main__':
 for a,o in [(26,20),(26,25),(31,25),(30,20),(46,0)]:
  m=make(a,o);con=linear(m,radians(30))
  for pre in [0,5,8]:
   print(a,o,pre,[go(m,con,pre,rt) for rt in [.14,.20,.3,.45]])
  if o==20 and a==26:go(m,con,8,.2,0,True)
