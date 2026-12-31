"""Run with V8.9 blend open."""
import bpy as b,math
from pathlib import Path
from mathutils import Vector
D=Path(__file__).resolve().parent
s=b.context.scene
s.frame_set(1)
obs=b.data.objects
for name,part in [('A8 Tub','Tub'),('A8 Tie','Beam')]:
 o=obs[name]
 b.ops.wm.stl_import(filepath=str(D/'geometry'/(part+'.stl')),use_scene_unit=False)
 a=b.context.object;mat=o.active_material;o.data=a.data;o.data.materials.append(mat)
 b.data.objects.remove(a,do_unlink=True)
 b.context.view_layer.update()
 assert (o.matrix_world.translation).length<.001
s.frame_set(1)
b.data.texts['START HERE'].write('\nV9.2 dry fit. 04R and 05R replace beam and tub together. See V9.2 README. No powered release.')
b.ops.wm.save_as_mainfile(filepath=str(D/'Marc-V9.2.blend'))
cam=s.camera;cam.animation_data_clear();cam.data.animation_data_clear()
s.cycles.samples=7;s.render.resolution_x=1200;s.render.resolution_y=860
def shot(n,names,eye,target,width):
 for obj in s.objects:
  if obj.type=='MESH':
   obj.animation_data_clear();obj.hide_render=obj.name not in names
 cam.location=eye;cam.rotation_euler=(Vector(target)-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=width
 s.render.filepath=str(D/(n+'.png'));b.ops.render.render(write_still=True)
parts=['A8 Tie','A8 Tub','R motor','L motor','R encoder','L encoder','R inner','L inner','A8 Pack']
shot('Interior',parts,(-180,155,260),(16,0,0),248)
obs['A8 Tie'].location.z+=43
shot('Drop',parts,(-156,195,145),(5,0,12),244)
