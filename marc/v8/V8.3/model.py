from base import *
D8=Path('../V8.2')
data=json.load(open(D8/'bounds.json'))
def get(n):
 p=D8/'revised'/(n+'.stl')
 if p.exists():return read(p)
 a=np.load(D8/'mesh'/(n+'.npz'));v,i=np.unique(a['v'].astype('f'),axis=0,return_inverse=True)
 t=i.flatten()[a['t']].astype('I');x=M(md.Mesh(v,t));return x if x.volume()>0 else M(md.Mesh(v,t[:,::-1].copy()))
g={n:get(n) for n in list(data)+[p.stem for p in (D8/'revised').glob('*clamp*')]}
if __name__=='__main__':
 for n,x in g.items():
  if n.startswith(('L ','A8 ','R rim','R hubbolt','R motorbolt','R insert','R keeper_screw','R horn_screw','R outboard','R inboard','R case','R plug','R encoder','R motor','R gear')):continue
  print(n,len(x.decompose()),*np.round(x.bounding_box(),1))
