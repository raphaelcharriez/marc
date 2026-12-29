from design import *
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
test=B(0,0,68,16,0,12)
for i,r in enumerate([.82,.86,.9,1.24,1.28,1.32,1.7,1.22]):
 x=-28+8*i;test-=C(x,0,r,-1,13)
test-=B(-34,8,7,7,-1,13)
plate('01-Pilots-PETG',('Thread strip',flat,test),('Bearing seat',flat,ring(0,20,16.1,0,7)),('Key seat',flat,read(Path('../V8.1A.3/stl/seat_test.stl'))))
plate('02-Key-PLA-CF',('Beam end',flat,read(Path('../V8.1A.3/stl/key_test.stl'))))
plate('03-Dummies-PETG',('Phone blank',back,g['S23']+sum([g['camera'+str(i)].translate((-.02,0,0)) for i in [-1,0,1]],M())),('Inert block',flat,g['A8 Pack']),('Regulator blank',flat,g['A8 Drive BEC']),('Adapter blank',flat,g['A8 Bus adapter']))
plate('04-Beam-PLA-CF',('A8 Tie',down))
plate('05-Tub-PETG','A8 Tub')
plate('06-Lid-PETG',('A8 Lid',down))
plate('07-Deck-PETG','A8 Shelf','Pack bridge','Bay bridge')
for a,d in [('R',1),('L',-1)]:
 outface=(-90*d,0,0);inface=(90*d,0,0)
 plate('08-'+a+'-Frame-PETG',*[(a+' '+n,inface if (a=='L' and n=='11_boss') else outface) for n in ['inner','outer','bridge','11_boss','13_keeper']],*([('A8 Retainer',inface)] if a=='L' else [('R 12_backer',inface)]),('A8 Guard '+str(d),outface))
 plate('09-'+a+'-Wheel-PETG',*[(a+' '+n,inface) for n in ['core','rear','disc','trim','collar93_0']])
 plate('10-'+a+'-Shell-PETG',(a+' 08_cover',outface),(a+' Medallion0',outface),(a+' Medallion1',outface))
plate('11-Tires-TPU',('R tire',(90,0,0)),('L tire',(-90,0,0)))
plate('12-Neck-PETG','29_spindle','27_collar','28_stop','Shoe1','Shoe-1')
plate('13-Bezel-PETG',('20_bezel',front),('Bridge-1',front),('Bridge1',front))
plate('14-Mask-Black-PETG',('21_mask',front))
plate('15-Head-PETG',('22_frame',front))
plate('16-Back-PETG',('23_back',front))
plate('17-Ears-Translucent-PETG','Ear-1','Ear1')
plate('18-Plugs-TPU',*[(n,front) for n in g if n.startswith('PortPlug')])
plate('19-Spacers-PETG',*[(side+' '+name,(90,0,0)) for side in ['R','L'] for name in ['front_head','front_shim','rear_in','rear_mid','rear_out']])
plate('00-Fit84-PETG',('623 test',flat,ring(0,8,5.05,0,4)),('M3 test',flat,ring(0,2.3,1.64,0,2)),('Shim seat',flat,ring(0,20,17.8,0,2)+ring(0,20,12,0,.5)),('S3 envelope',flat,B(0,0,23.5,18,0,6.5)),('Rocker dummy',flat,g['R ST3215']+g['R servo_tail']+g['R horn']))
def xml(e):return E.tostring(e,encoding='utf-8',xml_declaration=True)
with open('Print.csv','w') as f:
 w=csv.writer(f);w.writerow('plate part x_mm y_mm z_mm solid_cm3'.split())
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
