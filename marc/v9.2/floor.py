from learn import *
import mujoco as mj
data=np.load('../v9.1/neutral.npz')
d=np.load('bank.npz');ids=list(range(len(d["p"])))
# CAD rear is +X. Rotate 180 about Z to align with simulation.
verts={}
for k in ['A8 Tub','A8 Lid','A8 Tie','88 frame','R inner','L inner','20_bezel','22_frame','23_back']:
 a=data[k+'-v']
 if k=='A8 Tie':continue
 if k=='A8 Tub':continue
 verts[k]=a
for k in ['Beam','Tub']:
 raw=Path('geometry/'+k+'.stl').read_bytes()
 verts[k]=np.unique(np.ndarray(((len(raw)-84)//50,3,3),dtype='<f4',buffer=raw,offset=96,strides=(50,12,4)).reshape(-1,3),axis=0)
import sys
slow='--slow' in sys.argv
if slow:ids=[50]
with open('Soft.csv' if slow else 'Floor.csv','w') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['id','mu','part','min_mm','time_s'])
 for mu in [.25,.5]:
  q,A=run(1,mu,wheel_scale=.85 if slow else 1)(d['p'][ids])
  if slow:print(measure(q,A))
  for i,r in zip(ids,q):
   h,x,y,z=r[:,3:7].T
   X=-2*(x*z-h*y);Y=-2*(y*z+h*x);Z=1-2*(x*x+y*y)
   for k,a in verts.items():
    u,v,t=X,Y,Z
    off=r[:,2]*1000
    if k in ['R inner','L inner','Beam']:
     c=np.cos(r[:,8]);s=np.sin(r[:,8]);u=X*c+Z*s;t=-X*s+Z*c
    if k in ['20_bezel','22_frame','23_back']:
     c=np.cos(r[:,7]);s=np.sin(r[:,7]);u=X*c+Y*s;v=-X*s+Y*c;off=off+30*(u-X)
    b=a-[28,0,0]
    # Per-frame enclosing-box bound skips distant vertices.
    T=np.array([u,v,t]).T
    low=off+np.minimum(T*b.min(0),T*b.max(0)).sum(1)
    best=1e6
    for j in low.argsort():
     if low[j]>best:break
     val=off[j]+(b@T[j]).min()
     if val<best:best=val;time=j*.004
    w.writerow([i,mu,k,round(best,3),time])
