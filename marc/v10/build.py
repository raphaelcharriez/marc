"""Marc V10. Module +Z outboard. Chassis +Z up. All units mm."""
from pathlib import Path
import manifold3d as md, numpy as np, csv,struct, json,itertools
from collections import Counter
M=md.Manifold
root=Path(__file__).parent

def C(x,y,r,a,b,n=80):return M.cylinder(b-a,r,r,n).translate((x,y,a))
def B(x,y,w,h,a,b):return M.cube((w,h,b-a),True).translate((x,y,(a+b)/2))
def pill(x,u,r,a,b):return (C(x,0,r,a,b)+C(u,0,r,a,b)).hull()
def ring(x,ro,ri,a,b,y=0):return C(x,y,ro,a,b,144)-C(x,y,ri,a-1,b+1,96)
def moving(k):
 return not(k.startswith(('R ','L ')) and not k[2:].startswith(('13_','6804','keeper','case','ST','bus','servo')) or k.startswith(('A8 Guard','A8 Tie','A8 Retainer','Passive')))
def turn(a,q):return a.translate((-28,0,0)).rotate((0,q,0)).translate((28,0,0))
def load(name):
 with np.load('src/'+name+'.npz') as data:
  return {k[:-2]:M(md.Mesh(data[k].copy(),data[k[:-1]+'t'].copy())) for k in data.files if k.endswith('-v')}
g=load('scene')
raw=load('components')
p={int(k[1:4]):a for k,a in raw.items()}
names={int(k[1:4]):k for k in raw}
def hits(a,n=''):
 x,y=np.array(a.bounding_box()).reshape(2,3)
 for k,b in g.items():
  if k==n:continue
  u,v=np.array(b.bounding_box()).reshape(2,3)
  if all(x<v) and all(y>u):
   vol=abs((a^b).volume())
   if vol>.001:yield k,round(vol,3)
for i in [2,*range(21,31)]:
 p[i]=ring(0,2.6,1.625,0,p[i].bounding_box()[5])
 if i!=2:
  k=names[i][5:];a=g[k];x,y,z,X,Y,Z=a.bounding_box()
  g[k]=p[i].rotate((-90,0,0)).translate(((x+X)/2,y,(z+Z)/2))
for side,d,i,j in [('L',-1,32,77),('R',1,39,80)]:
 frame=g[side+' outer'];cover=g[side+' 08_cover']
 def bore(x,r,a,b):return C(x,0,r,a,b).rotate((-90*d,0,0))
 for x in [-7,82]:
  frame=(frame+bore(x,1.5,95.5,99.5))-bore(x,.86,95,100)
  cover=(cover+bore(x,1.65,99.5,104.5))-bore(x,1.15,99,105)
 g[side+' outer']=frame;g[side+' 08_cover']=cover
 p[i]=frame.rotate((-90*d,0,0));p[j]=cover.rotate((-90*d,0,0))
# Solid floor, rear G2 vertical cut and 60 mm converter lane
t=g['A8 Tub']+C(86,22,4.2,-19,-13)
t-=B(87,-9,21,61,-14,12)
t+=B(106,31,2,17, -12,12)
t-=B(104,31,12,12.9,-9.6,9.6)
t-=B(95,31,18,15,-10,10)
t+=B(87,-9,19,51,-15,-13)
for y in [-24,5]:
 for x in [77.5,96.5]:t-=B(x,y,1.8,4,-21,-10)
for y in [-29,-19,-12,-5,1,11]:
 t-=B(87,y,10,2.5,-21,-10)
# Removable logic buck shelf above drive converter, two wall ledges
for x in [76,98]:t+=B(x,-21,3,19,-15,1)
s=B(87,-21,23,19,1,3)
for x in [79.5,94.5]:s-=B(x,-21,1.6,4,0,4)
# Rear USB access and Feather extension
shelf=g['A8 Shelf']+B(83,-21,30,25,14,16)
for x in [55,91]:
 for y in [-33,-9]:shelf-=B(x,y,4,1.7,13,17)
t-=B(86,-21,29,26,13.6,19)
port=B(108,-21,20,15,16,25)
t-=port
lid=g['A8 Lid']-port
bridge=g['85 bridge']-B(86,-21,26,27,12,21)
# Route around deck at x=76
bridge+=B(86,-21,9,36,11,13)
for y in [-38,-4]:bridge+=B(86,y,9,3,11,19)
t-=B(86,-21,10,38,10.8,20)
g.update({'A8 Tub':t,'A8 Shelf':shelf,'A8 Lid':lid,'85 bridge':bridge,'Buck shelf':s,
'Feather':B(73.25,-21,52.5,23,17,24),'USB rear':B(117,-21,35,14,16.5,24.5),
'Drive':B(87,-9,17,50,-13,-3),'Logic':B(87,-21,12,12,3,10),
'Switch rear':B(95,31,26,12.8,-9.55,9.55),
'MG90S':B(-2,5,12.4,22.8,42,70.5)+B(-2,5,12.4,32.5,48,50.5)})
if __name__=="__main__":
 for k in ['A8 Tub','A8 Shelf','A8 Lid','85 bridge','Buck shelf','Feather','USB rear','Drive','Logic','Switch rear','MG90S','USB gauge','R outer','R 08_cover',*[names[i][5:] for i in range(21,26)]]:
  print(k,[round(a.volume()) for a in g[k].decompose()][:6],list(hits(g[k],k))[:10])
# Review outputs. Pin and pilot fits are explicitly tested apart from moving gear.
def check():
 rows=[]
 for k in ['USB gauge','USB rear','Feather','Switch rear','Logic','Drive','MG90S','Buck shelf','85 bridge','A8 Lid','A8 Shelf','R outer','L outer','R 08_cover','L 08_cover',*[names[i][5:] for i in range(21,31)]]:
  a=g[k];bad=list(hits(a,k));assert not bad,(k,bad)
  rows.append([k,'neutral','clear'])
 for n,a,k in [('Drive exits',B(87,-9,17,60,-13,-3),'Drive'),('Logic exits',B(87,-21,12,22,3,10),'Logic')]:
  assert not list(hits(a,k))
  rows.append([n,'5 mm each end','clear'])
 for r in [4,5,8]:
  rows.append(['horn OD '+str(2*r),'stop overlap mm3',round((C(-2,0,r,38.25,42)^g['28_stop']).volume(),3)])
 fixed={k:b for k,b in g.items() if not moving(k)}
 for k in ['A8 Tub','A8 Shelf','A8 Lid','85 bridge','Drive','Logic','Feather','Switch rear','Buck shelf']:
  for angle in np.arange(-12,12.1,.5):
   a=turn(g[k],angle)
   for n,b in fixed.items():
    u,v=np.array(a.bounding_box()).reshape(2,3);x,y=np.array(b.bounding_box()).reshape(2,3)
    if all(u<y) and all(v>x):assert abs((a^b).volume())<.01,(k,angle,n)
  rows.append([k,'49 poses vs running gear','clear'])
 with open('Checks.csv','w') as f:csv.writer(f,lineterminator='\n').writerows([['part','test','result'],*rows])
def make():
 global p
 p.update({19:bridge.rotate((0,90,90)),56:g['A8 Tub'],57:shelf,59:lid.rotate((180,0,0)),83:g['Saddle'],84:g['Buck shelf']})
 names.update({56:'P056 Tub',83:'P083 Saddle',84:'P084 Logic support'})
 jobs=[('Fit-Coupons',[1,2,3,6]),('S22-Gauge',[12]),('Seats',[7,8]),('Beam-end',[9]),('Case-horn',[13,14]),('Cradle',[15]),('Frame',[16]),('Dogs',[17,18]),('Interface',[19,84]),('Spacers',range(21,31)),('Left-frame',range(31,38)),('Right-frame',range(38,43)),('Left-wheel',range(43,48)),('Right-wheel',range(48,53)),('Tires',[53,54]),('Beam',[55]),('Tub',[56]),('Shelf',[57,83]),('Lid',[59]),('Neck',range(60,65)),('Bezel',range(65,68)),('Mask',[68]),('Head',[69]),('Ears',[70,71]),('Back',[72]),('Plugs',range(73,77)),('Left-shell',range(77,80)),('Right-shell',range(80,83))]
 layouts={};prints={}
 for i,(tag,keys) in enumerate(jobs,1):
  tag=f'{i:02}-{tag}'
  layouts[tag]=[names[k] for k in keys]
  for k in keys:
   a=p[k];prints[names[k]]=a.translate(tuple(-v for v in a.bounding_box()[:3]))
 assert set(prints)==set(names.values())
 out=Path('Phase1');out.mkdir(exist_ok=True);Path('Phase2-HOLD').mkdir(exist_ok=True)
 import zipfile,xml.etree.ElementTree as E
 def xml(e):return E.tostring(e,encoding='utf-8',xml_declaration=True)
 with open('Print.csv','w') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow('plate part x_mm y_mm z_mm solid_cm3'.split())
  for tag,labels in layouts.items():
   root=E.Element('model',unit='millimeter',xmlns='http://schemas.microsoft.com/3dmanufacturing/core/2015/02')
   res=E.SubElement(root,'resources');b=E.SubElement(root,'build');x=y=8;row=0
   for j,n in enumerate(labels,1):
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
   with zipfile.ZipFile((out if int(tag[:2])<3 else Path('Phase2-HOLD'))/(tag+'.3mf'),'w',zipfile.ZIP_DEFLATED) as file:
    file.writestr('[Content_Types].xml','<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
    file.writestr('_rels/.rels','<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
    file.writestr('3D/3dmodel.model',xml(root))
   with zipfile.ZipFile((out if int(tag[:2])<3 else Path('Phase2-HOLD'))/(tag+'.3mf')) as test:
    assert test.testzip() is None
    tree=E.fromstring(test.read('3D/3dmodel.model'))
    assert len(tree.findall('.//{*}item'))==len(labels)
 assert sorted(sum(layouts.values(),[]))==sorted(prints)
if __name__=='__main__':check();make()
