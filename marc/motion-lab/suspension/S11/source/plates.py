from export import *
import zipfile,xml.etree.ElementTree as ET
emit('coupon',B(0,0,45,11,0,10)-C(-16,0,1.65,-1,11)-C(-5,0,2.13,-1,11)-C(6,0,2.16,-1,11)-C(17,0,2.22,-1,11))
def plate(file,names):
 ns='http://schemas.microsoft.com/3dmanufacturing/core/2015/02'
 doc=ET.Element('model',unit='millimeter',xmlns=ns)
 resources=ET.SubElement(doc,'resources');build=ET.SubElement(doc,'build')
 x=y=10;h=0
 for i,n in enumerate(names,1):
  g=importmesh(out/(n+'.stl'))
  a,b,c,w,l,t=g.bounding_box()
  assert abs(c)<.001 and min(a,b)>-.001 and len(g.decompose())==1
  if x+w>173:x=10;y+=h+8;h=0
  assert y+l<215
  print(n,x,y,w,l)
  o=ET.SubElement(resources,'object',id=str(i),type='model',name=n)
  mesh=ET.SubElement(o,'mesh');verts=ET.SubElement(mesh,'vertices');tris=ET.SubElement(mesh,'triangles')
  m=g.to_mesh()
  for v in m.vert_properties:ET.SubElement(verts,'vertex',x=str(v[0]),y=str(v[1]),z=str(v[2]))
  for p,q,r in m.tri_verts:ET.SubElement(tris,'triangle',v1=str(p),v2=str(q),v3=str(r))
  ET.SubElement(build,'item',objectid=str(i),transform=f'1 0 0 0 1 0 0 0 1 {x} {y} 0')
  x+=w+8;h=max(h,l)
 with zipfile.ZipFile(file+'.3mf','w',zipfile.ZIP_DEFLATED) as z:
  z.writestr('[Content_Types].xml','<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
  z.writestr('_rels/.rels','<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
  z.writestr('3D/3dmodel.model',ET.tostring(doc,encoding='utf-8',xml_declaration=True))
 with zipfile.ZipFile(file+'.3mf') as z:
  assert z.testzip()==None
  for f in z.namelist():ET.fromstring(z.read(f))
plate('01-Fit',['coupon'])
plate('02-Right',['carrier_R','keeper_R','bench_top','bench_bottom']+['stop','lower','nut_spacer','lock_top','lock_bottom']*2)
