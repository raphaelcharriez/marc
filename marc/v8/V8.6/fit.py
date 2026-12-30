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
def align(n,r,center):
 a=read(d/(n+'.stl'))
 for rot in r:a=a.rotate(rot)
 return a.translate(tuple(center-np.mean(np.array(a.bounding_box()).reshape(2,3),0)))
new={'A8 Tie':align('A8 Tie',[(0,0,-90),(180,0,0)],[-41.8,0,1])}
for s,l in [(1,'R'),(-1,'L')]:
 n='A8 Guard '+str(s)
 new[n]=align(n,[(0,0,-90),(90*s,0,0)],[-15.6,s*(68.5-11.665852/2),0])
 for x in [-49.8,-33.8]:
  y=62.2*s
  new[l+' clamp '+str(x)]=C(x,y,1.5,-15,10)+C(x,y,2.75,10,13)+C(x,y,3.15,-10.75,-8.35,6)
g.update(new)
def moving(k):
 return not(k.startswith(('R ','L ')) and not k[2:].startswith(('13_','6804','keeper','case','ST','bus','servo')) or k.startswith(('A8 Guard','A8 Tie','A8 Retainer','Passive')))
def turn(a,q):return a.translate((-28,0,0)).rotate((0,q,0)).translate((28,0,0))
results=[]
def test(n,a,k,b,q):
 u,v=np.array(a.bounding_box()).reshape(2,3)
 x,y=np.array(b.bounding_box()).reshape(2,3)
 z=0
 if all(u<y) and all(v>x):
  hit=a^b
  assert hit.status()==md.Error.NoError
  z=abs(hit.volume())
 results.append([n,k,q,round(z,5)])
 if z>.001 and q in [0,-8,8]:print(n,k,q,round(z,4))
for n,a in new.items():
 for k,b in g.items():
  if k==n:continue
  for q in (range(-8,9) if moving(k) else [0]):test(n,a,k,turn(b,q),q)
for n in ['R inner','L inner','R 11_boss','R 12_backer','A8 Tub','A8 Tie','A8 Guard 1','A8 Guard -1']:
 assert abs(g[n].volume()-read(d/(n+'.stl')).volume())<.01,n
case=B(40.5,39.5,45.23,32,-12.365,12.365)
shaft=axial(28,0,2.95,54,57.4)
rear=axial(28,0,3,20.9,25)
for n,a in {'case box':case,'spline':shaft,'rear':rear,'case hole A':axial(57,-10.25,1,55.5,57.9),'case hole B':axial(57,10.25,1,55.5,57.9)}.items():
 for k,b in g.items():
  if k.startswith(('R ST','R servo','R case','R bus','R horn')):continue
  for q in ([0] if moving(k) else range(-8,9)):test(n,a,k,turn(b,q),q)
holes=[(-7,0),(7,0),(0,7),(0,-7)]
horn=axial(28,0,9.6,55.5,58.5)-axial(28,0,2.95,55,59)
for x,z in holes:horn-=axial(28+x,z,1,55,59)
new['R horn']=horn
for n,a in {'horn':horn,'head 6.0':axial(28,0,3,58.5,61),'tool 6.4':axial(28,0,3.2,58.5,90),**{'M2 '+str(i):axial(28+x,z,1,56.4,70.4) for i,(x,z) in enumerate(holes)}}.items():
 for k,b in g.items():
  if k.startswith(('R horn','R ST')):continue
  for q in (range(-8,9) if moving(k) else [0]):test(n,a,k,turn(b,q),q)
for n,a in new.items():
 if 'clamp' not in n:continue
 x,y,_=np.mean(np.array(a.bounding_box()).reshape(2,3),0)
 for k,b in g.items():
  if k!=n:test(n+' driver',C(x,y,2.5,13.01,65),k,b,0)
for i,(x,z) in enumerate(holes):
 for k,b in g.items():
  if k!='R horn_screw'+str(i):test('horn driver '+str(i),axial(28+x,z,1.9,72.01,115),k,b,0)
with open('Checks.csv','w') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['Trial','Neighbor','Pitch deg','Intersection mm3']);w.writerows(results)
print(len(results),set((n,k) for n,k,q,v in results if v>.001))
Path('geometry').mkdir(exist_ok=True)
for n,a in new.items():stl(Path('geometry')/(n+'.stl'),a)
# A relieved template locates the shaft relative to the case pair.
face=B(14.5,0,43,27,0,2)-C(0,0,5,-1,3)
for z in (-10.25,10.25):face-=C(29,z,1.2,-1,3)
disc=C(0,0,9.6,0,2)-C(0,0,3.25,-1,3)
for x,z in holes:disc-=C(x,z,1.15,-1,3)
printables={'Case-pattern':face,'Horn-pattern':disc}
for n,a in printables.items():
 stl(Path(n+'.stl'),a.translate(tuple(-np.array(a.bounding_box()[:3]))))
import zipfile, xml.etree.ElementTree as E
prints={n:read(Path(n+'.stl')) for n in printables}
layouts={'00R-patterns-PETG':list(prints)}
out=Path('.')
def xml(e):return E.tostring(e,encoding='utf-8',xml_declaration=True)
with open('Print.csv','w') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow('plate part x_mm y_mm z_mm solid_cm3'.split())
 for tag,names in layouts.items():
  root=E.Element('model',unit='millimeter',xmlns='http://schemas.microsoft.com/3dmanufacturing/core/2015/02')
  res=E.SubElement(root,'resources');b=E.SubElement(root,'build');x=y=8;row=0
  for j,n in enumerate(names,1):
   shape=prints[n];a,h,z,X,Y,Z=shape.bounding_box()
   assert len(shape.decompose())==1 and max(abs(a),abs(h),abs(z))<.001,n
   if x+X>220:y+=row+8;x=8;row=0
   assert y+Y<230
   obj=E.SubElement(res,'object',id=str(j),type='model',name=n)
   mesh=E.SubElement(obj,'mesh');verts=E.SubElement(mesh,'vertices');tris=E.SubElement(mesh,'triangles');m=shape.to_mesh()
   for v in m.vert_properties:E.SubElement(verts,'vertex',**dict(zip('xyz',map(str,v[:3]))))
   for t in m.tri_verts:E.SubElement(tris,'triangle',**dict(zip(['v1','v2','v3'],map(str,t))))
   E.SubElement(b,'item',objectid=str(j),transform=f'1 0 0 0 1 0 0 0 1 {x} {y} 0')
   w.writerow([tag,n,*np.round([X,Y,Z,shape.volume()/1000],2)]);x+=X+8;row=max(row,Y)
  with zipfile.ZipFile(out/(tag+'.3mf'),'w',zipfile.ZIP_DEFLATED) as file:
   file.writestr('[Content_Types].xml','<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
   file.writestr('_rels/.rels','<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
   file.writestr('3D/3dmodel.model',xml(root))
  with zipfile.ZipFile(out/(tag+'.3mf')) as test:
   assert test.testzip() is None
   tree=E.fromstring(test.read('3D/3dmodel.model'))
   assert len(tree.findall('.//{*}item'))==len(names)
assert sorted(sum(layouts.values(),[]))==sorted(prints)
