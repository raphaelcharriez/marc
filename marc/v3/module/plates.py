from pathlib import Path
import numpy as np, zipfile,struct,xml.etree.ElementTree as ET
R=Path(__file__).parent/'print'
files=sorted(R.glob('*.stl'));assert len(files)==10
def layout(name,parts):
 model=ET.Element('model',unit='millimeter',xmlns='http://schemas.microsoft.com/3dmanufacturing/core/2015/02')
 res=ET.SubElement(model,'resources');build=ET.SubElement(model,'build')
 rects=[]
 for idx,x,y in parts:
  p=files[idx];data=p.read_bytes()
  N=struct.unpack_from('<I',data,80)[0]
  t=np.ndarray((N,3,3),dtype='<f4',buffer=data,offset=96,strides=(50,12,4))
  verts,tri=np.unique(t.reshape(-1,3),axis=0,return_inverse=True)
  assert np.all(verts.min(0)>=-1e-4)
  u,v,_=verts.max(0);r=(x,y,x+u,y+v)
  assert r[2]<225 and r[3]<225
  for a,b,c,d in rects:assert x>=c+4 or y>=d+4 or r[2]+4<=a or r[3]+4<=b
  rects.append(r)
  obj=ET.SubElement(res,'object',id=str(idx+1),type='model',name=p.stem)
  mesh=ET.SubElement(obj,'mesh');vv=ET.SubElement(mesh,'vertices');tt=ET.SubElement(mesh,'triangles')
  for i,j,k in verts:ET.SubElement(vv,'vertex',x=str(i),y=str(j),z=str(k))
  for i,j,k in tri.reshape(-1,3):ET.SubElement(tt,'triangle',v1=str(i),v2=str(j),v3=str(k))
  ET.SubElement(build,'item',objectid=str(idx+1),transform=f'1 0 0 0 1 0 0 0 1 {x} {y} 0')
 with zipfile.ZipFile(R/(name+'.3mf'),'w',zipfile.ZIP_DEFLATED) as z:
  z.writestr('[Content_Types].xml','<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
  z.writestr('_rels/.rels','<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
  z.writestr('3D/3dmodel.model',ET.tostring(model,encoding='utf-8',xml_declaration=True))
 with zipfile.ZipFile(R/(name+'.3mf')) as z:
  for fn in z.namelist():ET.fromstring(z.read(fn))
  print(name,len(parts))
layout('First-fit',[(0,70,90)])
layout('Rigid',[(1,8,8),(2,8,46),(8,8,86),(9,8,134),(3,74,134),(4,150,8),(6,150,76),(7,150,152)])
layout('Flexible',[(5,77,77)])
