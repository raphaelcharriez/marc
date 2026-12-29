from pathlib import Path
exec(Path('../../v3/head/build.py').read_text().split('base=root.parent')[0].split('def importmesh')[0].replace("for folder in ('print','scene'): (root/folder).mkdir(exist_ok=True)",""))
def read(path):
 data=path.read_bytes();N=struct.unpack_from('<I',data,80)[0]
 t=np.ndarray((N,3,3),dtype='<f4',buffer=data,offset=96,strides=(50,12,4))
 v,i=np.unique(t.reshape(-1,3),axis=0,return_inverse=True)
 return M(md.Mesh(v.astype(np.float32),i.reshape(-1,3).astype(np.uint32)))
def rr(x,y,z,w,d,h,r):
 return M.cube((w-2*r,d-2*r,h-2*r),True).minkowski_sum(M.sphere(r,32)).translate((x,y,z))
def axial(x,z,r,y1,y2):
 return C(x,-z,r,y1,y2).rotate((-90,0,0))
P=Path('../../motion-lab/suspension/P2/scene')
def org(n):return read(next(P.glob('*_'+n+'.stl')))
