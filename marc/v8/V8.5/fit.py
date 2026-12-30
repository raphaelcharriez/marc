"""V8.5 signal-only interface. All dimensions in mm. Run from this folder."""
import sys,os,math
from pathlib import Path
here=Path(__file__).resolve().parent
base84=here.parent/'V8.4'
os.chdir(base84)
sys.path.insert(0,str(base84))
from model import *
g.update({p.stem:read(p) for p in Path('revised').glob('*.stl')})
rows=list(csv.reader(open('Parts.csv')))[1:]
g={r[1]:g[r[1]] for r in rows}
os.chdir(here)
def line(pts,r):
 balls=[M.sphere(r,16).translate(p) for p in pts]
 return M.batch_boolean([(a+b).hull() for a,b in zip(balls,balls[1:])],md.OpType.Add)
def size(obj):
 a=np.array(obj.bounding_box())
 return a[3:]-a[:3]
old=g.pop('A8 Bus adapter')
orig=g.pop('Bay bridge')
g.pop('Wire Rocker')
bridge=orig+B(86,22,16,23,17,19)
for y in (13.4,30.6):
 bridge-=B(86,y,6,2.1,16,20)
# Locator ribs at ends only. Keep both solder rows accessible.
for y in (14.6,29.4):
 for x in (79.8,92.2):
  bridge+=B(x,y,3.6,1.25,13.4,17.25)
pad=B(86,22,4.5,11,15,17)
pcb=B(86,22,10.16,12.7,12.96,15)
# Extra keep-out for underside solder tails and wire exits, without pin headers.
reserve=B(86,22,15,14,8,16.7)
rock=[(42,9,0),(48,7.8,1),(53,6,8),(68,6,10),(69,6,20),(76,6,20),(78,7,15),(78,10,9),(82,15,8),(89,18,10),(90,20,11.21)]
logic=[(82,24,11.66),(78,24,10),(76,20,13),(76,16,20),(69,15,21),(59,8,21),(53,6,24.2),(51,-7,24.2),(46,-8,22),(42,-10.7,20)]
new={'85 bridge':bridge,'85 insulator':pad,'85 shifter':pcb,'85 rocker lead':line(rock,1.75),'85 logic lead':line(logic,1.3)}
print('Pack',g['A8 Pack'].bounding_box())
check=[]
def scan(stage,n,v,k,u):
 a,b=np.array(v.bounding_box()).reshape(2,3);c,d=np.array(u.bounding_box()).reshape(2,3)
 z=abs((v^u).volume()) if np.all(b>c) and np.all(d>a) else 0
 check.append([stage,n,k,round(z,6)])
 if z>.001: print(stage,n,k,round(z,3))
def sweep(v,deg):
 return v.translate((-28,0,0)).rotate((0,deg,0)).translate((28,0,0))
def stationary(k):
 if k.startswith(('R ','L ')):return not k[2:].startswith(('13_','6804','keeper','case','ST','bus','servo'))
 return 'clamp' in k or k.startswith(('A8 Guard','A8 Tie','A8 Retainer','Passive'))
for n,v in {**new,'85 reserve':reserve}.items():
 for k,u in g.items():
  if (n,k) in [('85 rocker lead','R bus'),('85 logic lead','A8 Zero clearance')]:continue
  if stationary(k):
   for deg in range(-8,9):scan('pitch '+str(deg),n,sweep(v,deg),k,u)
  else:scan('static',n,v,k,u)
for (n,v),(k,u) in itertools.combinations(new.items(),2):scan('pair',n,v,k,u)
for z in range(1,51):
 for k in ['A8 Tub','A8 Pack','A8 Drive BEC','Pack bridge','R ST3215','R bus']:
  for n,v in [('bridge',bridge),('reserve',reserve)]:scan('insert '+str(z),n,v.translate((0,0,z)),k,g[k])

# Check a slightly larger sleeve on the tight logic run, except at its intended termination.
sleeve=line(logic,1.65)
for n,v in {**g,'bridge':bridge}.items():
 if n!='A8 Zero clearance':scan('logic +0.35 radial','sleeve',sleeve,n,v)
# With the shelf removed, fold the loose controller tail upwards on the +Y side.
park=logic[:4]+[(71,14,27),(60,12,32),(49,10,38),(34,9,46)]
parked=line(park,1.3)
assert abs(np.linalg.norm(np.diff(park,axis=0),axis=1).sum()-np.linalg.norm(np.diff(logic,axis=0),axis=1).sum())<4
for z in range(0,61):
 scan('pack lift '+str(z),'pack',g['A8 Pack'].translate((0,0,z)),'parked lead',parked)
 for n,v in new.items():
  if n!='85 logic lead':scan('pack lift '+str(z),'pack',g['A8 Pack'].translate((0,0,z)),n,v)
assert max(row[-1] for row in check)<.001
assert np.allclose(size(g['A8 Pack']),[58,31,16])
with open('checks.csv','w') as f:
 w=csv.writer(f,lineterminator='\n')
 w.writerow(['Stage','Pairs','Maximum overlap mm3'])
 for stage in ['static','pitch','pair','insert','logic','pack']:
  vols=[r[-1] for r in check if r[0].startswith(stage)]
  w.writerow([stage,len(vols),max(vols)])
print(len(check),'checks passed')
Path('geometry').mkdir(exist_ok=True)
for n,v in new.items():
 assert len(v.decompose())==1
 stl(Path('geometry')/(n+'.stl'),v)
printables={'85-Bay-bridge-PETG':bridge.rotate((180,0,0)), '85-Board-gauge':M.cube((10.16,12.7,2.04))}
for n,v in printables.items():
 p=Path(n+'.stl')
 stl(p,v.translate(tuple(-a for a in v.bounding_box()[:3])))
 clone=read(p)
 assert len(clone.decompose())==1 and abs(clone.volume()-v.volume())<.02
 print(n,clone.bounding_box())
Path('routes.json').write_text(json.dumps(dict(rocker=rock,logic=logic,service=park),indent=2)+'\n')
with open('rise.csv','w') as f:
 w=csv.writer(f,lineterminator='\n')
 w.writerow(['baud','assumed pF','10k to 75 percent us','half bit us','fraction of half bit'])
 for speed in [38400,115200,1000000]:
  for pf in [30,60,100,150,250]:
   rise=1e-6*10000*pf*math.log(4)
   half=5e5/speed
   w.writerow([speed,pf,round(rise,3),round(half,3),round(rise/half,3)])
import zipfile, xml.etree.ElementTree as E
prints={n:read(Path(n+'.stl')) for n in printables}
layouts={'07S-interface-PETG':list(prints)}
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
