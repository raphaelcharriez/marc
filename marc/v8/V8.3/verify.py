from base import *
from zipfile import ZipFile
from xml.etree import ElementTree as ET
count=0;printed=set()
for file in sorted(Path('plates').glob('*.3mf')):
 with ZipFile(file) as z:
  assert z.testzip()==None
  root=ET.fromstring(z.read('3D/3dmodel.model'))
  boxes=[]
  for obj,item in zip(root.findall('.//{*}object'),root.findall('.//{*}item'),strict=True):
   n=obj.attrib['name'];v=np.array([[float(a.attrib[k]) for k in 'xyz'] for a in obj.findall('.//{*}vertex')],dtype='f')
   t=np.array([[int(a.attrib[k]) for k in ('v1','v2','v3')] for a in obj.findall('.//{*}triangle')],dtype='I')
   a=M(md.Mesh(v,t));assert a.volume()>0 and len(a.decompose())==1 and a.status()==md.Error.NoError,n
   assert abs(a.volume()-read(Path('STL',n+'.stl')).volume())<.05,n
   lo=v.min(0);hi=v.max(0);offset=np.array(list(map(float,item.attrib['transform'].split()[-3:])))
   lo+=offset;hi+=offset
   assert lo[2]==0 and min(lo[:2])>=7.99 and max(hi[:2])<230
   for x,y in boxes:assert any(lo[:2]>=y[:2]+7.98) or any(x[:2]>=hi[:2]+7.98)
   boxes.append((lo,hi));count+=1;printed.add(n)
   area=a.slice(.1).area()
   if area<.075*np.prod(hi[:2]-lo[:2]):print('low contact',n,round(area))
assert count==len(printed)==len(list(Path('STL').glob('*.stl')))
print('Verified',count)
