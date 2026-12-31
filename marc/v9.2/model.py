"""Run after extract.py, with V8.4 on PYTHONPATH."""
from base import *
d=Path('../V8.4/STL')
data=np.load('../v9.1/neutral.npz')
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
