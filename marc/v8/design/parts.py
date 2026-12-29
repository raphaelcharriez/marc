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
D=Path('concept');D.mkdir(exist_ok=True)
a={}
def put(name,shape):
 a[name]=shape;stl(D/(name+'.stl'),shape)
# envelope, cut removable lid along seam above drive openings
outer=rr(26,0,4.5,162,109,47,13)
inner=rr(26,0,4.5,158.4,105.4,43.4,11.2)
shell=outer-inner
shell-=B(-23,0,36,150,-15,15)
shell-=B(38,0,53,150,-14,14)-B(38,0,60,90,-16,16)
for y in range(-36,37,8):
 shell-=rr(105,y,4,12,3.8,20,1.8)
for sign in [-1,1]:
 flank=B(30,sign*54.8,57,1.4,-16,16)-B(38,sign*55,53,5,-14,14)
 shell+=flank
put('Tub',shell^B(20,0,300,300,-40,17.6))
put('Lid',(shell^B(20,0,300,300,18,50))-C(-2,0,11,20,40))
put('Tie',B(-29.3,0,6,137,-5,5)-B(-29.3,0,3,139,-3.5,3.5))
put('Retainer',axial(28,0,9.6,-58.5,-55.5)-axial(28,0,3,-60,-53))
# tray separated from servo cavity
tray=B(40,-27,63,36,-17.2,-5)-B(40,-27,59.5,32.5,-15.5,-4)
for x in [23,57]:tray-=B(x,-27,8,42,-13,-2)
put('Cradle',tray^inner)
put('Pack',rr(40,-27,-7.5,58,31,16,2))
put('Shelf',B(34,0,76,89,14,16)-B(-14,0,16,95,13,16))
for n,x,y,w,h in [('Feather',23,-23,52.2,22.8),('Driver',11,24,22,17),('IMU',45,24,23,26)]:
 put(n,B(x,y,w,h,16,18))
 put(n+' chip',B(x,y,10,10,18,21))
 for j in range(6):put(n+' pad'+str(j),C(x-6.35+j*2.54,y+h/2-2,.85,18,18.2,24))
put('Power bay',inner^(B(86,0,27,91,-16,17)-B(86,0,24,88,-14,18)))
for n,y,l in [('Drive BEC',-24,36),('Bus adapter',18,39)]:
 put(n,rr(86,y,-.5,19,l,27,2))
for n,g in a.items():print(n,int(g.volume()),len(g.decompose()))
for sign in [-1,1]:
 put('Shelf bracket '+str(sign),inner^B(36,sign*48.6,40,8.2,14,16))
for sign in [-1,1]:
 cheek=rr(-23.2,sign*62.25,0,35,12.5,30,5)
 cheek-=B(-29.3,0,6.6,150,-5.3,5.3)
 cheek-=B(-18,0,13,150,-8,8)
 cheek-=B(-22,0,2,150,-10,10)
 put('Guard '+str(sign),cheek)
