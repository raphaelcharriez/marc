"""Blender 5.2. Start from ../v9.2/Marc-V9.2.blend."""
import bpy as b
from pathlib import Path
from mathutils import Vector
D=Path(__file__).resolve().parent
s=b.context.scene
s.frame_set(1)
obs=b.data.objects
def mat(n,c):
 m=b.data.materials.new(n);m.use_nodes=True;m.diffuse_color=(*c,1);m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(*c,1);return m
names=[]
for p,color in zip(sorted((D/'geometry').glob('*.stl')),[(.2,.48,.73),(.25,.31,.34),(.03,.44,.42),(.95,.37,.08),(.16,.15,.13)],strict=True):
 b.ops.wm.stl_import(filepath=str(p),use_scene_unit=False)
 o=b.context.object;o.name=p.stem;names.append(o.name)
 o.data.materials.append(mat(o.name,color))
for n in ['A8 Pack','A8 Drive BEC','Pack bridge','Wire Pack mock lead']:b.data.objects.remove(obs[n],do_unlink=True)
cam=s.camera;cam.animation_data_clear();cam.data.animation_data_clear()
s.cycles.samples=7;s.render.resolution_x=1200;s.render.resolution_y=860
def shot(n,names,eye,target,width):
 for obj in s.objects:
  if obj.type=='MESH':
   obj.animation_data_clear();obj.hide_render=obj.name not in names
 cam.location=eye;cam.rotation_euler=(Vector(target)-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=width
 s.render.filepath=str(D/(n+'.png'));b.ops.render.render(write_still=True)
shot('Installed',names+['A8 Tub','pack 1','pack -41'],(78,-127,208),(50,-20,-5),142)
for n,dz in zip(names,[20,0,0,44,31]):obs[n].location.z+=dz
shot('Retention',names,(121,-124,99),(46,-20,14),135)
