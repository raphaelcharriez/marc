"""Run after extract.py, with V8.4 on PYTHONPATH."""
from base import *
d=Path('../V8.4/STL')
data=np.load('neutral.npz')
g={}
for name in data.files:
 if not name.endswith('-v'):continue
 n=name[:-2]
 if n=="Plane":continue
 v,i=np.unique(data[name].astype('f'),axis=0,return_inverse=True)
 t=i.ravel()[data[n+'-t']].astype('I')
 try:a=M(md.Mesh(v,t))
 except Exception:raise ValueError(n)
 if a.volume()<0:a=M(md.Mesh(v,t[:,::-1].copy()))
 if a.status()!=md.Error.NoError:print('bad',n)
 g[n]=a
def moving(k):
 return not(k.startswith(('R ','L ')) and not k[2:].startswith(('13_','6804','keeper','case','ST','bus','servo')) or k.startswith(('A8 Guard','A8 Tie','A8 Retainer','Passive')))
def turn(a,q):return a.translate((-28,0,0)).rotate((0,q,0)).translate((28,0,0))
with open('Sweep.csv','w') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['deg','moving','fixed','overlap_mm3'])
 fixed={k:b for k,b in g.items() if not moving(k)}
 bounds={k:np.array(b.bounding_box()).reshape(2,3) for k,b in fixed.items()}
 for angle in range(-20,21):
  for n,a in g.items():
   if not moving(n):continue
   u=turn(a,angle)
   x,y=np.array(u.bounding_box()).reshape(2,3)
   for k,(l,h) in bounds.items():
    if all(x<h-.0001) and all(y>l+.0001):
     v=abs((u^fixed[k]).volume())
     if v>.01:w.writerow([angle,n,k,round(v,3)])
