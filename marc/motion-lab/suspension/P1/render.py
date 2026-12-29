from pathlib import Path
src=Path('../../../v3/module/view.py').read_text()
exec(src[:src.index('meta=json')])
exec(src[src.index('def aim'):src.index('def aim')+src[src.index('def aim'):].index('\nfor loc')])
for loc,w,size in [((-140,-290,440),4500000,340),((350,-100,240),1900000,350),((50,400,290),3700000,310)]:
 b.ops.object.light_add(type='AREA',location=loc);o=b.context.object;o.data.energy=w;o.data.size=size;aim(o,(28,60,0))
b.ops.object.camera_add(location=(-100,162,345));cam=b.context.object;s.camera=cam;cam.data.type='ORTHO';cam.data.ortho_scale=238;aim(cam,(37,12,6))
s.world=b.data.worlds.new('studio');s.world.color=(.77,.82,.85)
s.render.engine='CYCLES';s.cycles.samples=10;s.render.resolution_x=1100;s.render.resolution_y=760;s.render.resolution_percentage=100
parts={}
for p in Path('scene').glob('*.stl'):
 n=p.stem
 b.ops.wm.stl_import(filepath=str(p.resolve()),use_scene_unit=False)
 o=b.context.object;o.name=n;parts[n]=o
 o.rotation_euler.x=-pi/2
 o.data.materials.append(colors['rubber' if n in ['tire','rear'] else 'brass' if n in ['gearbox','hub','shaft','front_tube','rear_tube'] else 'pcb' if n=='encoder' else 'dark' if n in ['motor','plug','vise_tab','tab'] else 'ivory' if n in ['outer','core','trim'] else 'sage' if n in ['inner','bridge','disc'] else 'steel'])
 e=o.modifiers.new('Edge','BEVEL');e.width=.1;e.segments=3
 o.modifiers.new('Normals','WEIGHTED_NORMAL')
def render(n):
 s.render.filepath=str(Path(n+'.png').resolve());b.ops.render.render(write_still=True)
cam.location=(-110,-325,-160);aim(cam,(38,0,-12))
b.ops.wm.save_as_mainfile(filepath=str(Path('Marc-P1.blend').resolve()))
render('assembled')
for n,o in parts.items():
 if n in ['gearbox','motor','encoder','plug','shaft']:d=-37
 elif n in ['inner','tab'] or n.startswith(('clamp','motorbolt')):d=-15
 elif n in ['hub','disc'] or n.startswith(('hubbolt','rimnut')):d=4
 elif n in ['core','tire','front_bolt'] or n.startswith('rimbolt'):d=32
 elif n in ['outer','front_lock'] or n.startswith('bolt'):d=81
 elif n.startswith('624') or n.startswith('front_'):d=53
 else:d=0
 o.location.y-=d
 if n.startswith(('lock','collar')):o.hide_render=True
 if n.startswith('624_93'):o.hide_render=True
cam.location=(-335,-235,-135);cam.data.ortho_scale=262;aim(cam,(33,-25,-10))
render('spread')
