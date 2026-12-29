from model import *
def state(d):
 q=(d.qpos[7]+d.qpos[10])/2
 u=(d.qvel[6]+d.qvel[9])/2
 t=pitch(d);w=d.qvel[4]
 return np.array([.034*(.5*(d.qpos[8]+d.qpos[11])+t+q),t,q,.034*(.5*(d.qvel[7]+d.qvel[10])+w+u),w,u])
def apply(m,d,u,n=2):
 d.ctrl[:2]=u[0];d.ctrl[2:]=u[1]
 mj.mj_step(m,d,nstep=n)
def linear(m,q):
 t,tau=eq(m,q);ref=np.array([0.,t,q,0.,0.,0.]);act=np.array([0.,q+tau/6])
 def settle(x):
  d=mj.MjData(m);p,t0,a,v,w,b=x+ref
  pose(m,d,a,t0)
  d.qpos[8]=d.qpos[11]=p/.034-t0-a
  d.qvel[4]=w;d.qvel[6]=d.qvel[9]=b;d.qvel[7]=d.qvel[10]=v/.034-w-b
  mj.mj_forward(m,d)
  jac=np.zeros((3,m.nv));mj.mj_jacBody(m,d,jac,None,3)
  d.qvel[:3]=[v,0,0]-jac@d.qvel
  return d
 def advance(y):
  d=settle(y[:6]);apply(m,d,y[6:]+act,4)
  return state(d)
 eps=.00001
 M=np.array([(advance(y)-advance(-y))/(2*eps) for y in np.eye(8)*eps]).T
 A=M[:,:6];B=M[:,6:]
 Q=np.diag([30,10,15,1,.1,.04]);R=np.diag([180,80])
 P=Q
 for i in range(700):
  K=np.linalg.solve(R+B.T@P@B,B.T@P@A)
  P=Q+A.T@P@(A-B@K)
 return ref,act,K,settle
if __name__=='__main__':
 for a,of in [(46,0),(26,20),(26,26)]:
  m=make(a,of);ref,act,K,setter=linear(m,radians(30))
  print(a,of,K.round(3),ref.round(3),act)
  d=setter([0,.02,0,0,0,0])
  for j in range(500):
   apply(m,d,act-K@(state(d)-ref))
   if j in (0,50,100,200,499):print(j,state(d).round(3),d.ctrl[0].round(4))
