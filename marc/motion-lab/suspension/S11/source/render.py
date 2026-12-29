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
for p in Path('scene').glob('*.stl'):
 n=p.stem
 if n.startswith('spring'):
  x=int(n[6:]);curve=b.data.curves.new(n,'CURVE');curve.dimensions='3D';curve.bevel_depth=.28;curve.bevel_resolution=4
  path=curve.splines.new('POLY');path.points.add(480)
  for i,pt in enumerate(path.points):
   t=i/480;pt.co=(x+3.465*cos(t*13.2*pi),61.25+3.465*sin(t*13.2*pi),3.68+17.04*t,1)
  o=b.data.objects.new(n,curve);s.collection.objects.link(o)
 else:
  b.ops.wm.stl_import(filepath=str(p.resolve()),use_scene_unit=False);o=b.context.object
  e=o.modifiers.new('Edge','BEVEL');e.width=.1;e.segments=3
  o.modifiers.new('Normals','WEIGHTED_NORMAL')
 parts[n]=o;o.name=n
 o.data.materials.append(colors['brass' if n.startswith('spring') else 'ivory' if n in ['keeper','top','bottom'] else 'dark' if n=='servo' or n.startswith('stop') else 'sage' if n=='case' else 'steel'])
def render(n):
 s.render.filepath=str(Path(n+'.png').resolve());b.ops.render.render(write_still=True)
b.ops.wm.save_as_mainfile(filepath=str(Path('Suspension.blend').resolve()))
render('assembled')
parts['keeper'].location.y=44
parts['bearing'].location.y=22
parts['top'].location.z=15
parts['bottom'].location.z=-9
for n,o in parts.items():
 if n.startswith(('spring','stop')):o.location.z=12
 if n.startswith('nut'):o.location.z=-9
 if n.startswith('bolt'):o.location.z=15
cam.location=(-167,332,125);aim(cam,(28,74,5));cam.data.ortho_scale=126
render('exploded')
