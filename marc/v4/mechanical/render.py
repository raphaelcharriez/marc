from pathlib import Path
import bpy as b
base=Path(__file__).parent
src=(base.parent.parent/'v3/head/view.py').read_text()
exec(src[:src.index('parts={}')].replace('root=Path(__file__).parent',"root=base.parent.parent/'v3/head'"))
from mathutils import Vector
palette={}
for folder in ['head','chassis']:palette.update(json.loads((base.parent.parent/'v3'/folder/'scene.json').read_text()))
parts={};meta={}
for p in sorted((base/'scene').glob('*.stl')):
 b.ops.wm.stl_import(filepath=str(p),use_scene_unit=False)
 o=b.context.object;o.name=p.stem;parts[o.name]=o
 o.data.materials.append(colors[palette.get(o.name,['steel'])[0]])
 e=o.modifiers.new('Edge','BEVEL');e.width=.18;e.segments=2
 o.modifiers.new('Normals','WEIGHTED_NORMAL')
exec((base.parent.parent/'v3/head/view.py').read_text().split('def spot')[1].split('original=')[0].join(['def spot','']).replace('-57.45','-37.45').replace('-57.95','-37.95').replace('-57.35','-37.35'))
exec(src[src.index('def aim'):src.index('for f,(title')])
s.render.resolution_x=1100;s.render.resolution_y=960;s.cycles.samples=6
cam.location=(-540,-440,228);aim(cam,(4,0,60));cam.data.ortho_scale=351
for area in b.context.screen.areas:
 if area.type=='VIEW_3D':
  area.spaces.active.overlay.show_overlays=False;area.spaces.active.region_3d.view_perspective='CAMERA'
b.ops.wm.save_as_mainfile(filepath=str(base/'Marc-4.1.blend'))
s.render.filepath=str(base/'Marc.png');b.ops.render.render(write_still=True)
