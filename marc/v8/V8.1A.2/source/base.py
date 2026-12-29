"""Marc 3.3. Module +Z outboard. Chassis +Z up. All units mm."""
from pathlib import Path
import manifold3d as md, numpy as np, csv,struct, json,itertools
from collections import Counter
M=md.Manifold
root=Path(__file__).parent

def C(x,y,r,a,b,n=80):return M.cylinder(b-a,r,r,n).translate((x,y,a))
def B(x,y,w,h,a,b):return M.cube((w,h,b-a),True).translate((x,y,(a+b)/2))
def pill(x,u,r,a,b):return (C(x,0,r,a,b)+C(u,0,r,a,b)).hull()
def ring(x,ro,ri,a,b,y=0):return C(x,y,ro,a,b,144)-C(x,y,ri,a-1,b+1,96)
def D(x,y,a,b,c):return C(x,y,1.5+c/2,a,b)^B(x,y-1,6,4+c,a-1,b+1)
parts={};meta={}
def add(n,g,color,layer,printable=True,flip=False):
 assert g.status()==md.Error.NoError and g.volume()>0,n
 parts[n]=g;meta[n]=[color,layer,printable,flip]
def stl(p,g):
 mesh=g.to_mesh();v=mesh.vert_properties[:,:3].astype(float);t=mesh.tri_verts
 a,b,c=v[t].transpose(1,0,2);cross=np.cross(b-a,c-a)
 norm=np.linalg.norm(cross,axis=1)
 assert np.all(norm>1e-10),(p,norm.min())
 edges=Counter((int(a),int(b)) for tri in t for a,b in zip(tri,np.roll(tri,-1)))
 assert all(n==1 and edges[b,a]==1 for (a,b),n in edges.items()),p
 with open(p,'wb') as f:
  f.write(struct.pack('<80sI',b'Marc 3.3 bench mm',len(t)))
  for normal,vs in zip(cross/norm[:,None],v[t]):f.write(struct.pack('<12fH',*normal,*vs.flatten(),0))
def printfile(n,g,flip=False):
 if flip:g=g.rotate((180,0,0))
 x,y,z,*_=g.bounding_box()
 assert len(g.decompose())==1,n
 stl(root/'print'/(n+'.stl'),g.translate((-x,-y,-z)))
# Side-module local coordinates: X rearward, Y up, Z outboard.
def world(g,k=1):
 g=g.mirror((0,1,-1)).translate((0,74.5,0))
 return g if k==1 else g.mirror((0,1,0))

def read(path):
 data=path.read_bytes();N=struct.unpack_from('<I',data,80)[0]
 t=np.ndarray((N,3,3),dtype='<f4',buffer=data,offset=96,strides=(50,12,4))
 v,i=np.unique(t.reshape(-1,3),axis=0,return_inverse=True)
 return M(md.Mesh(v.astype(np.float32),i.reshape(-1,3).astype(np.uint32)))
def rr(x,y,z,w,d,h,r):
 return M.cube((w-2*r,d-2*r,h-2*r),True).minkowski_sum(M.sphere(r,32)).translate((x,y,z))
def axial(x,z,r,y1,y2):
 return C(x,-z,r,y1,y2).rotate((-90,0,0))
P=Path('input')
def org(n):return read(next(P.glob('*_'+n+'.stl')))
