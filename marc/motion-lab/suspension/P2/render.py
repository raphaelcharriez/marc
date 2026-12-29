from pathlib import Path
src=Path('../../../v3/module/view.py').read_text()
exec(src[:src.index('meta=json')])
exec(src[src.index('def aim'):src.index('def aim')+src[src.index('def aim'):].index('\nfor loc')])
for loc,w,size in [((-140,-290,440),4500000,340),((350,-100,240),1900000,350),((50,400,290),3700000,310)]:
 b.ops.object.light_add(type='AREA',location=loc);o=b.context.object;o.data.energy=w;o.data.size=size;aim(o,(28,60,0))
b.ops.object.camera_add(location=(-70,335,90));cam=b.context.object;s.camera=cam;cam.data.type='ORTHO';cam.data.ortho_scale=112;aim(cam,(28,65,5))
s.world=b.data.worlds.new('studio');s.world.color=(.77,.82,.85)
s.render.engine='CYCLES';s.cycles.samples=10;s.render.resolution_x=1100;s.render.resolution_y=940;s.render.resolution_percentage=100
parts={}
from mathutils import Matrix
cam.data.ortho_scale=242
s.render.resolution_y=740
s.render.resolution_x=1100
for p in sorted(Path('scene').glob('*.stl')):
 group,n=p.stem.split('_',1)
 if n.startswith('spring'):
  curve=b.data.curves.new(n,'CURVE');curve.dimensions='3D';curve.bevel_depth=.28;curve.bevel_resolution=4
  path=curve.splines.new('POLY');path.points.add(300)
  for j,pt in enumerate(path.points):
   t=j/300;pt.co=(float(n[6:])+3.465*cos(t*13.2*pi),61.25+3.465*sin(t*13.2*pi),3.68+17.04*t,1)
  o=b.data.objects.new(n,curve);s.collection.objects.link(o)
 else:
  b.ops.wm.stl_import(filepath=str(p.resolve()),use_scene_unit=False);o=b.context.object
  e=o.modifiers.new('Edge','BEVEL');e.width=.10;e.segments=2
  o.modifiers.new('Normals','WEIGHTED_NORMAL')
 parts[n]=o;o.name=n
 color='steel'
 if n in ['tire','rear']:color='rubber'
 if n in ['inner','bridge','10_carrier','bottom']:color='sage'
 if n in ['13_keeper','top','outer','core','trim','08_cover','disc']:color='ivory'
 if n in ['ST3215','motor','servo_tail','plug'] or n.startswith(('lower','stop')):color='dark'
 if n in ['gearbox','hub'] or n.startswith(('spring','insert')):color='brass'
 if n=='encoder':color='pcb'
 o.data.materials.append(colors[color])
 o.hide_render=n=='bus';o.hide_viewport=n=='bus'
 if group=='fixed' and not n.startswith('spring'):continue
 for i,a,z in [(1,0,0),(21,-8,0),(41,4,0),(61,0,0),(81,0,2.2),(101,0,-2.2),(121,0,0)]:
  if n.startswith('spring'):
   o.scale.z=(16.48-z)/16.48;o.location.z=20.72*(1-o.scale.z)
  else:
   o.matrix_world=Matrix.Translation((0,0,z))
   if group=='rocker':o.matrix_world=o.matrix_world@Matrix.Translation((28,0,0))@Matrix.Rotation(radians(a),4,'Y')@Matrix.Translation((-28,0,0))
  for k in ['location','rotation_euler','scale']:o.keyframe_insert(k,frame=i)
s.frame_start=1;s.frame_end=121;s.render.fps=25;s.frame_set(1)
def shot(name,pos,target):
 cam.location=pos;aim(cam,target)
 s.render.filepath=str(Path(name+'.png').resolve());b.ops.render.render(write_still=True)
shot('inside',(-115,-290,107),(36,63,0))
b.ops.wm.save_as_mainfile(filepath=str(Path('Marc-P2.blend').resolve()))
shot('outside',(-128,400,107),(36,69,0))
parts['top'].hide_render=True
parts['08_cover'].hide_render=True
shot('open',(-110,-190,260),(37,67,0))
cam.location=(-68,-336,102);aim(cam,(37,70,0))
s.render.engine='BLENDER_WORKBENCH'
s.display.shading.color_type='MATERIAL'
s.display.shading.show_cavity=True
s.display.render_aa='8'
s.render.resolution_percentage=80
s.render.filepath=str(Path('frames').resolve())+'/'
b.ops.render.render(animation=True)
