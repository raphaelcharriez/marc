"""Run on Marc-V9.8.blend."""
import bpy as b
from pathlib import Path
D=Path(__file__).resolve().parent
s=b.context.scene
s.frame_set(1)
cam=s.camera
cam.animation_data_clear()
cam.data.animation_data_clear()
cam.location=(32,0,320)
cam.rotation_euler=(0,0,0)
cam.data.ortho_scale=180
s.cycles.samples=10
s.render.resolution_x=1250
s.render.resolution_y=1000
s.render.resolution_percentage=100
s.render.film_transparent=True
s.render.image_settings.color_mode='RGBA'
names=['A8 Tub']
for step,tags in [('Empty',[]),('Fit',['Jack','Switch','Fuse']),('Cord',['Battery','Input','Fused','Output','Return']),('Close',['Dummy','Saddle'])]:
 names.extend('98 '+t for t in tags)
 for o in s.objects:
  if o.type=='MESH':
   o.animation_data_clear()
   o.hide_render=o.name not in names
 s.render.filepath=str(D/(step+'.png'))
 b.ops.render.render(write_still=True)
