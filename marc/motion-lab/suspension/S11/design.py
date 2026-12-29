from pathlib import Path
src=Path('../../../v3/head/build.py').read_text()
exec(src[:src.index('# Head axis')])
db={p.stem:importmesh(p) for p in Path('../../../v4/mechanical/scene').glob('*.stl')}
def hits(g,others):
 a,b=np.array(g.bounding_box()).reshape(2,3)
 for n,v in others.items():
  c,d=np.array(v.bounding_box()).reshape(2,3)
  if np.all(b>c+.001) and np.all(d>a+.001):
   h=g^v
   if h.volume()>.002:yield n,np.round(h.bounding_box(),2)
fixed={n:g for n,g in db.items() if not n.endswith(('_R','_L')) and not n.startswith(('hub','insert'))}
if __name__=='__main__':
 for z in [-4,4]:
  for n,g in db.items():
   if n.endswith('_R'):
    for j,b in hits(g.translate((0,0,z)),fixed):print(z,n,j,b)
