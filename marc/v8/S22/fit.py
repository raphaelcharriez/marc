"""Run from this directory with Python, numpy and manifold3d. Local axes in mm."""
import os,sys
from pathlib import Path
here=Path(__file__).resolve().parent
src=here.parent/'V8.4'
sys.path.insert(0,str(src))
os.chdir(src)
from model import *
g.update({f.stem:read(f) for f in Path('revised').glob('*.stl')})
os.chdir(here)
for folder in ('parts','STL','plates'): Path(folder).mkdir(exist_ok=True)
def box(x,X,y,Y,z,Z):return B((x+X)/2,(y+Y)/2,X-x,Y-y,z,Z)
def slab(x,X,y,Y,z,Z,r):
 return md.CrossSection.square((Z-z-2*r,Y-y-2*r),True).offset(r,md.JoinType.Round,quality=80).extrude(X-x).rotate((0,90,0)).translate((x,(y+Y)/2,(z+Z)/2))
# +Y earpiece, +Z side keys, -X display. Only the outer dimensions are manufacturer values.
body=slab(-37.15,-29.55,-73,73,56.7,127.3,6)
island=slab(-29.6,-25.55,26,73,102.3,127.3,4)
keys=box(-35,-31.7,-7,51,127.2,128.3)
dummy=body+island+keys
plug=box(-37.35,-29.35,-119,-73,85.5,98.5)
port=box(-38.1,-28.6,-120,-72.9,84.5,99.5)
# Optical clearance for a 40 degree half-angle with 2.25 mm entrance radius.
def cone(r):return M.cylinder(10,r+10*np.tan(np.deg2rad(40)),r,96).rotate((0,90,0)).translate((-47.15,68,92))
bezel=g['20_bezel']-port-cone(2.8)-box(-36,-20,-9,53,126.9,129)
# Tapered black return hides the ivory cut edge without an extra part.
limit=box(-46,-39,70.9,84,78,106)
bezel-=cone(4.6)^box(-48,-38.7,55,84,78,106)
mask=(g['21_mask']+(cone(4.25)^limit))-cone(2.8)
# Rear arch with standard screw seats. Clear the key edge during rear insertion.
arch=g['Bridge1']+box(-26.5,-22.45,35.6,44.4,96,131)
arch-=box(-31,-24.8,34,46,101.4,129.2)
arch-=M.cylinder(5,2.3,2.3,64).rotate((0,90,0)).translate((-26,40,131.6))
g.update({'20_bezel':bezel,'21_mask':mask,'Bridge1':arch})
# Contact pads are compressed envelopes. Select by actual gap.
pads={}
for y in [-40,40]:
 for z in ([68,115] if y<0 else [68,89]):
  pads[f'Pad {y} {z}']=box(-29.55,-28.5,y-2,y+2,z-4,z+4)
parts={'20_bezel':bezel,'21_mask':mask,'Bridge1':arch,'S22':body,'S22 island':island,'S22 keys':keys,'USB gauge':plug,**pads}
fixed={k:v for k,v in g.items() if k in ['22_frame','23_back','20_bezel','21_mask','Bridge1','Bridge-1','Shoe1','Shoe-1'] or k.startswith(('bridge (','face (','rear (','PortPlug','RGB(','Wire '))}
tests=[]
def test(label,item,against):
 for name,obj in against.items():
  volume=(item^obj).volume()
  tests.append([label,name,round(volume,6)])
  if volume>.0001:print('CLASH',label,name,round(volume,3))
test('mask seating',mask,{'20_bezel':bezel})
test('device',dummy,fixed)
test('USB',plug,dict(fixed,**{'S22':dummy}))
test('front camera',cone(2.25),fixed)
test('visible 132 x 60',box(-48,-37.15,-66,66,62,122),fixed)
test('arch',arch,{k:v for k,v in fixed.items() if k!='Bridge1' and not k.startswith('bridge (')})
for name,p in pads.items():test(name,p,dict(fixed,**{'S22':dummy}))
for step in range(1,21):
 test('insert '+str(step),dummy.translate((step,0,0)),{'20_bezel':bezel,'21_mask':mask})
with open('checks.csv','w') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['test','part','intersection_mm3']);w.writerows(tests)
for k,v in parts.items():
 print(k,len(v.decompose()),v.status())
 stl(Path('parts')/(k+'.stl'),v)
assert max(t[2] for t in tests)<.0001
import zipfile,xml.etree.ElementTree as E
out=Path('plates');out.mkdir(exist_ok=True)
Path('STL').mkdir(exist_ok=True)
layouts={};prints={}
def plate(tag,*items):
 layouts[tag]=[]
 for row in items:
  if type(row)==str:row=(row,(0,0,0))
  n,r,*src=row;a=(src[0] if src else g[n]).rotate(r)
  x,y,z,X,Y,Z=a.bounding_box()
  if Y-y>X-x:a=a.rotate((0,0,90))
  a=a.translate(tuple(-v for v in a.bounding_box()[:3]))
  assert n not in prints and len(a.decompose())==1,n
  prints[n]=a;layouts[tag].append(n)
  stl(Path('STL')/(n+'.stl'),a)
flat=(0,0,0);down=(180,0,0);front=(0,90,0);back=(0,-90,0)
plate('03S-S22-gauge-PETG',('S22 gauge',back,dummy))
plate('13S-Bezel-PETG',('20_bezel',back),('Bridge-1',back),('Bridge1',(90,0,0)))
plate('14S-Mask-Black-PETG',('21_mask',back))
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
# Verify the actual serialized triangle soups, independent of Blender.
for tag,names in layouts.items():
 with zipfile.ZipFile(out/(tag+'.3mf')) as z:
  root=E.fromstring(z.read('3D/3dmodel.model'))
  placed=[]
  for node,item in zip(root.findall('.//{*}object'),root.findall('.//{*}item')):
   v=np.array([[float(e.get(k)) for k in 'xyz'] for e in node.findall('.//{*}vertex')],dtype='f')
   faces=np.array([[int(e.get(k)) for k in ['v1','v2','v3']] for e in node.findall('.//{*}triangle')],dtype='I')
   obj=M(md.Mesh(v,faces));copy=read(Path('STL')/(node.get('name')+'.stl'))
   for a in (obj,copy):
    assert a.status()==md.Error.NoError and len(a.decompose())==1 and a.volume()>0
   assert abs(obj.volume()-copy.volume())<.01
   shift=np.array(item.get('transform').split()[-3:],float)
   lo=v.min(0)+shift;hi=v.max(0)+shift
   assert abs(lo[2])<.001 and min(lo[:2])>=0 and max(hi[:2])<230
   assert all(np.any(lo>=b) or np.any(hi<=a) for a,b in placed)
   placed.append((lo,hi))
print(len(tests),'fit checks and',len(prints),'print mesh pairs passed')
