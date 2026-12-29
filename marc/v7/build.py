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
for p in sorted((base/'scene').glob('*.stl')):
 n=p.stem
 if n.startswith('guide_'):continue
 g='05  Electronics' if n in ['S3','DRV','IMU','Pack envelope'] else '03  Neck' if n.startswith(('27','28','29','6805','shim','Tongue','SG')) else '04  Body' if n.startswith(('14','15','16','17','26')) else '02  Phone' if n.startswith(('camera','S23')) else '01  Head'
 load(p,n,'blue' if n=='Pack envelope' else palette.get(n,['steel'])[0],g)
exec(('def spot'+(v/'v3/head/view.py').read_text().split('def spot')[1].split('original=')[0]).replace('-57.','-37.'))
for n,o in parts.items():
 if n.startswith(('Eye','Glint','Camera')):put(o,'02  Phone')
for k,side in [(1,'R'),(-1,'L')]:
 for p in sorted(list((v/'motion-lab/suspension/P2/scene').glob('*.stl'))+list((base/'scene').glob('guide_*'))):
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
  b.ops.wm.save_as_mainfile(filepath=str(base/'Marc-V7.blend'))
 b.ops.render.render(write_still=True)
shot('Marc',(-550,-405,196),(13,0,63),336,True)
shot('Profile',(20,-580,70),(30,0,63),300)
for n,o in parts.items():
 if n.startswith(('26','20','Eye','Glint','Camera','L 08','L outer','L bridge','L core','L tire','L rear','L trim')):o.hide_render=True
shot('Inside',(-300,-540,215),(22,0,60),345)
for g,col in groups.items():
 for o in col.objects:
  o.hide_render=False
  if g[0] in 'LR':o.location.y+=90 if g[0]=='R' else -90
  if g[:2] in ('01','02'):o.location.z+=90
  if o.name=='26_cowl':o.location.z+=65
  if g=='03  Neck':o.location.z+=65
  if o.name in ['17_cassette','Pack envelope']:o.location.z-=35
b.data.objects['Plane'].location.z=-75
shot('Layers',(-510,-370,345),(15,0,88),507)
