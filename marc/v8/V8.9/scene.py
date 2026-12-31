"""Run with V8.7 blend open."""
import bpy as b,math
from pathlib import Path
from mathutils import Vector
D=Path(__file__).resolve().parent
s=b.context.scene
s.frame_set(1)
obs=b.data.objects
for part,file,center,angle in [('disc','Disc-14',61, -90),('hub','Hub-14-10',64,90)]:
 o=obs['R 87 '+part]
 b.ops.wm.stl_import(filepath=str(D/(file+'.stl')),use_scene_unit=False)
 a=b.context.object
 mat=o.active_material
 for v in a.data.vertices:
  v.co-=Vector((11.35,11.35,2.5 if part=='disc' else 4.5))
  v.co=Vector((28+v.co.x,center-v.co.z*angle/90,v.co.y*angle/90))
 o.data=a.data
 o.data.materials.append(mat)
 b.data.objects.remove(a,do_unlink=True)
for i,x in enumerate([25,55]):
 o=obs['87 bar '+str(x)]
 if i:b.data.objects.remove(o,do_unlink=True);continue
 b.ops.wm.stl_import(filepath=str(D.parent/'V8.8/88-Frame.stl'),use_scene_unit=False)
 a=b.context.object
 mat=o.active_material
 for v in a.data.vertices:v.co=Vector((18.5+v.co.x,37-v.co.y,-19-v.co.z))
 o.data=a.data;o.data.materials.append(mat);o.name='88 frame'
 b.data.objects.remove(a,do_unlink=True)
b.context.view_layer.update()
for n in ['R 87 disc','R 87 hub','88 frame']:
 o=obs[n];print(n,[tuple(round(x,2) for x in o.matrix_world@Vector(o.bound_box[i])) for i in [0,6]])
b.data.texts['START HERE'].write('\nV8.9 P14 gap 0.10. R 87 disc and hub now have four printed dogs. Dry trial only.')
b.ops.wm.save_as_mainfile(filepath=str(D/'Marc-V8.9.blend'))
cam=s.camera;cam.animation_data_clear();cam.data.animation_data_clear()
s.cycles.samples=7;s.render.resolution_x=1200;s.render.resolution_y=860
def shot(n,names,eye,target,width):
 for obj in s.objects:
  if obj.type=='MESH':
   obj.animation_data_clear();obj.hide_render=obj.name not in names
 cam.location=eye;cam.rotation_euler=(Vector(target)-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=width
 s.render.filepath=str(D/(n+'.png'));b.ops.render.render(write_still=True)
obs['R 87 disc'].location.y-=12
shot('Dogs',['R 87 disc','R 87 hub'],(92,110,42),(28,57,0),61)
shot('Sockets',['R 87 disc','R 87 hub'],(92,4,42),(28,57,0),61)
