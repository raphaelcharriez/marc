from pathlib import Path
base=Path(__file__).resolve().parent
v=base.parent
src=(v/'v3/head/view.py').read_text()
exec(src[:src.index('parts={}')].replace('root=Path(__file__).parent',"root=v/'v3/head'"))
palette={}
for folder in ['head','chassis']:palette.update(json.loads((v/'v3'/folder/'scene.json').read_text()))
parts={};meta={};groups={}
def put(o,label):
 if label not in groups:
  groups[label]=b.data.collections.new(label);s.collection.children.link(groups[label])
 for col in list(o.users_collection):col.objects.unlink(o)
 groups[label].objects.link(o)
def load(p,n,col,group,k=1):
 b.ops.wm.stl_import(filepath=str(p),use_scene_unit=False)
 o=b.context.object;o.name=n;parts[n]=o
 if k<0:o.scale.y=-1
 o.data.materials.append(colors[col])
 e=o.modifiers.new('Edge','BEVEL');e.width=.15;e.segments=3;e.harden_normals=True
 o.modifiers.new('Normals','WEIGHTED_NORMAL');put(o,group)
 return o
palette.update({f'Power_{n}':[c] for n,c in zip('Pack Alarm Fuse XT30 Adapter UBEC Latch Button Hood Shelf Leads'.split(),'blue pcb light brass pcb dark pcb dark ivory sage steel'.split())})
palette.update({'Power_Carrier':['sage'],'Power_Grommet':['dark'],'Power_Fuse':['brass']})
colors['signal']=material('signal',(.95,.22,.03))
colors['control']=material('control',(.08,.42,.93))
for p in sorted((base/'routes').glob('*.stl')):
 load(p,'Wire '+p.stem,'signal' if p.stem in ('Feed','Link') else 'control' if p.stem.startswith('Servo') else 'brass','07  Cable gauges')
for p in sorted((base/'scene').glob('*.stl')):
 n=p.stem
 if n.startswith('guide_'):continue
 g='06  Power' if n.startswith('Power_') else '05  Electronics' if n in ['S3','DRV','IMU','Pack envelope'] else '03  Neck' if n.startswith(('27','28','29','6805','shim','Tongue','SG')) else '04  Body' if n.startswith(('14','15','16','17','26')) else '02  Phone' if n.startswith(('camera','S23')) else '01  Head'
 load(p,n,'blue' if n=='Pack envelope' else 'ink' if n=='21_mask' else 'ivory' if n.startswith(('PortPlug','Cheek')) else palette.get(n,['steel'])[0],g)
exec(('def spot'+(v/'v3/head/view.py').read_text().split('def spot')[1].split('original=')[0]).replace('-57.','-37.'))
for n,o in parts.items():
 if n.startswith(('Eye','Glint','Camera')):put(o,'02  Phone')
for k,side in [(1,'R'),(-1,'L')]:
 for p in sorted(list((v/'motion-lab/suspension/P2/scene').glob('*.stl'))+list((base/'scene').glob('guide_*'))+list((base/'rocker').glob('rocker_M*'))+list((base/'rocker').glob('rocker_P*'))):
  if (base/'rocker'/p.name).exists():p=base/'rocker'/p.name
  group,n=p.stem.split('_',1)
  if group=='fixed':continue
  tag=side+'  '+group
  if n.startswith('spring'):
   cu=b.data.curves.new(n,'CURVE');cu.dimensions='3D';cu.bevel_depth=.28;cu.bevel_resolution=4
   path=cu.splines.new('POLY');path.points.add(240)
   for j,pt in enumerate(path.points):
    t=j/240;pt.co=(float(n[6:])+3.465*cos(t*13.2*pi),k*(61.25+3.465*sin(t*13.2*pi)),3.68+17.04*t,1)
   o=b.data.objects.new(side+n,cu);o.data.materials.append(colors['brass']);put(o,tag);continue
  c='steel'
  if n in ['tire','rear']:c='rubber'
  if n in ['inner','bridge','10_carrier']:c='sage'
  if n in ['13_keeper','outer','core','trim','08_cover','disc']:c='ivory'
  if n in ['ST3215','motor','servo_tail','plug'] or n.startswith(('lower','stop')):c='dark'
  if n in ['gearbox','hub'] or n.startswith('insert'):c='brass'
  if n.startswith('Medallion'):c='ivory'
  if n in ['encoder','bus']:c='pcb'
  load(p,side+' '+n,c,tag,k)
exec(src[src.index('def aim'):src.index('for f,(title')])
s.render.resolution_x=1300;s.render.resolution_y=1100;s.cycles.samples=10
s.render.image_settings.file_format='PNG'
def shot(name,pos,target,width,save=False):
 cam.location=pos;aim(cam,target);cam.data.ortho_scale=width
 s.render.filepath=str(base/(name+'.png'))
 if save:
  for area in b.context.screen.areas:
   if area.type=='VIEW_3D':
    area.spaces.active.overlay.show_overlays=False;area.spaces.active.region_3d.view_perspective='CAMERA';area.spaces.active.shading.color_type='MATERIAL'
  b.ops.object.select_all(action='DESELECT')
  b.ops.wm.save_as_mainfile(filepath=str(base/'Marc-V7.4.blend'))
 b.ops.render.render(write_still=True)
for col,pig,power in [('light',(1,.31,.005,1),4),('warm',(1,.62,.21,1),1.25)]:
 bs=colors[col].node_tree.nodes.get('Principled BSDF')
 bs.inputs['Emission Color'].default_value=pig;bs.inputs['Emission Strength'].default_value=power
for o in s.objects:
 if o.name.startswith('Eye'):o.scale.y=1.01;o.scale.z=.99
 if o.type=='LIGHT':o.data.color=(1,.909,.835)
 if o.type=='MESH' and o.name.endswith(('tire','rear','08_cover','20_bezel','Ear1','Ear-1','26_cowl')):
  o.data.set_sharp_from_angle(angle=.52)
  for f in o.data.polygons:f.use_smooth=True
  o.modifiers[-1].keep_sharp=True
s.world.color=(.82,.69,.61)
# continuous studio floor
floor=b.data.objects['Plane'];floor.scale=(15,15,1);cam.data.clip_end=70000
colors['light'].node_tree.nodes.get('Principled BSDF').inputs['Emission Color'].default_value=(1,.245,.003,1)
s.view_settings.look='AgX - Medium High Contrast'
for o in s.objects:
 if o.type=='LIGHT':o.data.energy*=.8

s.render.resolution_x=1380;s.render.resolution_y=1120;s.cycles.samples=12
s.render.use_compositing=True
tree=b.data.node_groups.new('Amber light','CompositorNodeTree')
s.compositing_node_group=tree
tree.interface.new_socket(name='Image',in_out='OUTPUT',socket_type='NodeSocketColor')
rl=tree.nodes.new('CompositorNodeRLayers');gl=tree.nodes.new('CompositorNodeGlare');print(list(gl.inputs.keys()),flush=True)
try:gl.inputs['Type'].default_value='Fog Glow'
except:pass
gl.inputs['Threshold'].default_value=1.8;gl.inputs['Strength'].default_value=1.1;gl.inputs['Size'].default_value=.36
end=tree.nodes.new('NodeGroupOutput');tree.links.new(rl.outputs[0],gl.inputs[0]);tree.links.new(gl.outputs[0],end.inputs[0])
shot('Ivory',(-610,363,141),(15,0,64),311,True)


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
