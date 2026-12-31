from pathlib import Path
import numpy as np,csv,json
W=Path('../v8/lab/wild')
src=(W/'physics.py').read_text().replace("open('mass.csv')","open(W/'mass.csv')").replace('if mu==.25:', 'if False:').replace('-.14 .14','-.314159 .314159').replace('.098*v','.285*v').replace('*4.8*wheel_scale','*9*wheel_scale')
exec(src)
exec((W/'search.py').read_text().split('from physics import *')[1].split('if __name__')[0])
def measure(q,A):
 F,_,_,_=metrics(A)
 w,x,y,z=q[:,:,3:7].transpose(2,0,1)
 a=q[:,:,8]
 rx=2*(x*z-w*y)*np.cos(a)-(1-2*(x*x+y*y))*np.sin(a)
 ry=2*(y*z+w*x)
 gaps=np.stack([q[:,:,2]+rx*l+ry*r-.034 for r in [.084,-.084] for l in [.046,-.065]],2)*1000
 gap=gaps.max((1,2));duration=(gaps.max(2)>1).sum(1)*4
 F[:,9]=gap*.001
 j=np.degrees(abs(a).max(1))
 return np.column_stack([F,j,duration,np.degrees(abs(A[:,:,3]).max(1)),np.degrees(np.max(abs(np.diff(a,axis=1)),1)/.004)])
def batch(sim,p):
 return np.vstack([measure(*sim(p[i:i+64])) for i in range(0,len(p),64)])
if __name__=='__main__':
 rng=np.random.default_rng(910)
 sim=run(1,.25);archive={}
 for gen in range(55):
  p=rng.normal(0,2,(64,57));p[:,-1]=rng.uniform(.04,.19,64)
  if archive:
   pop=list(archive.values())
   for i in range(52):
    v=pop[rng.integers(len(pop))][1]
    p[i]=v.copy();p[i,:56]+=rng.normal(0,.5,56);p[i,-1]=np.clip(v[-1]+rng.normal(0,.02),.038,.25)
  F=batch(sim,p)
  for v,f in zip(p,F):
   path,yaw,bob,neck,end,_,_,_,radius,gap,T,I,_,_,_,angle,ms,tilt,speed=f
   if radius>.36 or tilt>35 or angle>19 or yaw>5.8:continue
   key=tuple(int(t//r) for t,r in zip([min(gap*1000,9),bob,yaw,path,angle],[1,1,1.5,.15,6]))
   score=bob+gap*500+ms*.002+neck*.15-end
   if key not in archive or archive[key][0]<score:archive[key]=(score,v.copy())
  if gen%10==0:print(gen,len(archive),flush=True)
 p=np.array([v for _,v in archive.values()])
 a=batch(sim,p);b=batch(run(1,.5),p)
 np.savez('bank.npz',p=p,a=a,b=b)
 print(len(p),a.max(0),b.max(0))
