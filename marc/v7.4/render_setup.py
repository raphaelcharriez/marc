from pathlib import Path
p=Path('build.py')
s=Path('../v7.3/build.py').read_text().replace('Marc-V7.3','Marc-V7.4').replace('for p in sorted((base/',"""palette.update({'Power_Carrier':['sage'],'Power_Grommet':['dark'],'Power_Fuse':['brass']})
colors['signal']=material('signal',(.95,.22,.03))
colors['control']=material('control',(.08,.42,.93))
for p in sorted((base/'routes').glob('*.stl')):
 load(p,'Wire '+p.stem,'signal' if p.stem in ('Feed','Link') else 'control' if p.stem.startswith('Servo') else 'brass','07  Cable gauges')
for p in sorted((base/""")
s=s.split("shot('Back'")[0]+"""
shot('Rear',(530,-355,186),(30,0,57),322)
def isolate(names):
 for o in s.objects:
  if o.type in ('MESH','CURVE') and o.name!='Plane':o.hide_render=not o.name.startswith(names)
isolate(('Power_','26_cowl','Bolt_'))
for n,o in parts.items():
 if n=='Power_Hood':o.location.x+=46
 if n.startswith('Bolt_') and not n.endswith('_2'):o.location.x+=64
 if n in ['Power_Leads','Power_Pack','Power_XT30','Power_Fuse','Power_Alarm','Power_Shelf']:o.hide_render=True
shot('Service',(365,-332,180),(65,0,2),245)
isolate(('Power_Carrier','Power_Grommet','Power_UBEC','Power_Adapter','Power_Latch','Bolt_'))
for n,o in parts.items():
 if n.startswith('Bolt_') and not n.endswith('_2'):o.hide_render=True
shot('Carrier',(510,28,117),(76,0,1),147)
isolate(('15_rails','17_cassette','Power_Shelf','Power_Pack','Power_Alarm','TrayBolt_','Nut_'))
for n,o in parts.items():
 if n.startswith('Nut_'):o.location.z+=7
 if n=='17_cassette':o.location.z-=15
 if n.startswith('TrayBolt_'):o.location.z-=24
 if n=='Power_Pack':o.location.z-=4
 if n=='Power_Alarm':o.location.z+=18
 if n=='Power_Shelf':o.location.z+=6
b.data.objects['Plane'].location.z=-55
shot('Lock',(-200,-337,221),(3,0,-10),194)
isolate(('15_rails','Power_XT30','Power_Fuse','Wire ','Power_Carrier','Power_Grommet','R plug','L plug','L motor','R motor','R bus','L bus','R ST3215','L ST3215'))
shot('Routes',(21,-90,400),(16,0,-5),202)
"""
p.write_text(s)
