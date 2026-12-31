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
import math
old=[n for n in g if n.startswith(('R case_screw','R horn_screw'))]+['R 11_boss','R 12_backer','R horn']
for n in old:g.pop(n)
# Z floor and case bottom. Servo axis stays at X28 Z0.
def cradle(width=45.23,height=24.73,offset=12.5,depth=32):
 left=28+offset-width/2
 rear=55.5-depth
 top=-height/2
 tray=B(39.5,29,47,24,-17.8,top)
 tray+=B(left-1.05,31,1.7,20,top-.2,-7)
 tray+=B(49.8,rear-1.25,3.4,2,top-.2,-7)
 for y in [27,39]:tray-=B(39,y,55,3.5,-18,-16.3)
 tray-=B(40,27.8,55,8.4,-18,-16.9)
 return tray
tray=cradle()
hardware={}
bars={}
for x in [25,55]:
 bar=B(x,27,13,20,-20.6,-19)
 for y in [21,33]:
  tray-=C(x,y,1.75,-19,-11)+C(x,y,3.4,-15.25,-11,6)
  bar-=C(x,y,1.75,-22,-18)
  hardware[f'87 bolt {x} {y}']=C(x,y,1.5,-20.6,-12.6)+C(x,y,2.8,-22.8,-20.6)+(C(x,y,3.16,-15.25,-12.85,6)-C(x,y,1.53,-16,-12))
 bars[f'87 bar {x}']=bar
# Two separate through-wrap bands with lap under tray
cass={'87 tray':tray,'R ST3215':B(40.5,39.5,45.23,32,-12.365,12.365),'R servo_tail':axial(28,0,3,20.9,23.5),'87 spline':axial(28,0,2.95,55.5,57.4)}
for y in [27,39]:
 cass['87 strap '+str(y)]=B(39.5,y,49.2,2.5,-16.95,13.1)-B(39.5,y,48,4,-16.3,12.5)
def adapter(p):
 boss=axial(28,0,9.94,59.5,66.5)+axial(28,0,11.35,66.5,68.5)
 back=axial(28,0,11.35,58.5,59.5)
 horn=axial(28,0,9.6,55.5,58.5)-axial(28,0,3,55,59)
 screws={}
 for j in range(4):
  t=j*math.pi/2
  x,z=28+7*math.cos(t),7*math.sin(t)
  boss-=axial(x,z,1,61.9,69)
  screws['R 87 rail '+str(j)]=axial(x,z,1,62.4,70.4)+axial(x,z,2,70.4,72)
  t+=math.pi/4
  x,z=28+p/2*math.cos(t),p/2*math.sin(t)
  bore=axial(x,z,1.15,58,69)
  back-=bore
  boss-=bore+axial(x,z,2.15,66.5,69)
  horn-=axial(x,z,1,55,59)
  screws['R 87 drive '+str(j)]=axial(x,z,1,56.5,66.5)+axial(x,z,2,66.5,68.1)
 center=axial(28,0,3.35,58,69)
 return {'R 87 hub':boss-center,'R 87 disc':back-center,'R 87 horn':horn,**screws}
for n in list(cass):
 if n in g:g.pop(n)
for p in [14,13]:
 new={**cass,**bars,**hardware,**adapter(p)}
 for n,a in new.items():
  for k,b in {**g,**new}.items():
   if k==n:continue
   for q in (range(-8,9) if moving(k)!=moving(n) else [0]):test(str(p)+' '+n,a,k,turn(b,q),q)
print('hits',set((n,k) for n,k,q,v in results if v>.001))
# Service with top assembly, lid, electronics deck, unplugged leads, bus and tray hardware removed.
skip=('A8 Driver','A8 S3','A8 Zero','A8 IMU','A8 Shelf','A8 Lid','lid ','shelf ','85 logic','85 rocker','R bus','Wire Yaw','Wire Ear','Wire Logic')
for n,a in cass.items():
 for k,b in {**g,**adapter(14)}.items():
  if k.startswith(skip) or b.bounding_box()[2]>25:continue
  for i in range(54):
   dy=min(6,i*.5);dz=max(0,i-12)
   test('lift '+n,a.translate((0,-dy,dz)),k,b,i)
print('lift',set((n,k) for n,k,q,v in results if n.startswith('lift') and v>.001))
# Access from outside with rail retained, cover and outer shell removed.
for k,b in {**g,**adapter(14)}.items():
 if k not in ['R outer','R 08_cover','R 87 horn','R ST3215']:
  test('center driver',axial(28,0,2.85,58.51,115),k,b,0)
for x in [25,55]:
 for y in [21,33]:
  for k,b in g.items():test('bottom driver '+str((x,y)),C(x,y,2.8,-65,-22.81),k,b,0)
with open('Checks.csv','w') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['Trial','Neighbor','Pitch deg or lift step','Intersection mm3']);w.writerows(results)
print(Counter(n.split()[0] for n,k,q,v in results))
assert not any(v>.001 for n,k,q,v in results)
Path('geometry').mkdir(exist_ok=True)
for n,a in {**cass,**hardware,**bars,**adapter(14)}.items():stl(Path('geometry')/(n+'.stl'),a)
printables={'Tray':tray,'Clamp-A':bars['87 bar 25'],'Clamp-B':bars['87 bar 55']}
for p in [14,13]:
 for name in ['hub','disc']:
  printables[name+str(p)]=adapter(p)['R 87 '+name].rotate((-90,0,0))
for n,a in printables.items():
 stl(Path(n+'.stl'),a.translate(tuple(-np.array(a.bounding_box()[:3]))))
import zipfile, xml.etree.ElementTree as E
prints={n:read(Path(n+'.stl')) for n in printables}
layouts={'00C-cradle-PETG':list(prints)}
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
