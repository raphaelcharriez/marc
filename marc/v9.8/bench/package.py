from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
import csv,xml.etree.ElementTree as ET
here=Path(__file__).resolve().parent
root=here.parent
files=[next(d.glob(n+'-*.3mf')) for d,n in [(root,'35'),(root.parent/'v9.7','33'),(root,'34')]]
dims={}
for d in [root,root.parent/'v9.7']:
 for r in list(csv.reader((d/'Print.csv').open()))[1:]:
  if not r[0].startswith('32'):dims[r[1]]=r[2:5]
seen=set()
with (here/'Record.csv').open('w') as f:
 w=csv.writer(f,lineterminator='\n')
 w.writerow(['item','target_x','target_y','target_z','actual_x','actual_y','actual_z','status','notes'])
 for n in ['Machine','Nozzle','Plate','PLA','Settings','Time and grams','Pilot and cap']:
  w.writerow([n]+['']*6+['Pending',''])
 for file in files:
  with ZipFile(file) as z:
   assert z.testzip() is None
   model=ET.fromstring(z.read('3D/3dmodel.model'))
   assert model.get('unit')=='millimeter'
   for obj in model.findall('.//{*}object'):
    name=obj.get('name')
    vs=obj.findall('.//{*}vertex')
    for axis,target in zip('xyz',dims[name]):
     vals=[float(v.get(axis)) for v in vs]
     assert abs(min(vals))<.001 and abs(max(vals)-float(target))<.01
    seen.add(name)
    w.writerow([name,*dims[name],'','','','Pending',''])
 assert seen==set(dims)
 for n in ['Hardware comparison','Tub flatness','Probe','Cords','Finger gap','Removal 1','Removal 2','Damage and photos']:
  w.writerow([n]+['']*6+['Pending',''])
out=root.parents[1]/'office/Marc-V98-First-Print.zip'
with ZipFile(out,'w',ZIP_DEFLATED) as z:
 for f in files+[here/'Pilot.stl',here/'Guide.pdf',here/'Record.csv',root/'Routes.csv',*sorted(here.glob('*.png'))]:
  z.write(f,f.name)
with ZipFile(out) as z:assert z.testzip() is None and len(z.namelist())==11
print(sorted(seen))
