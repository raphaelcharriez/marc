"""Blender 5.2. Start from ../S22/Marc-S22.blend."""
import bpy as b
from pathlib import Path
from mathutils import Vector
D=Path(__file__).resolve().parent
s=b.context.scene
s.frame_set(1)
obs=b.data.objects
def mat(n,c):
 m=b.data.materials.new(n);m.use_nodes=True;m.diffuse_color=(*c,1);m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(*c,1);return m
colors={'85 bridge':(.84,.77,.62),'85 shifter':(.018,.39,.33),'85 insulator':(.22,.26,.3),'85 rocker lead':(.95,.27,.035),'85 logic lead':(.045,.26,.53)}
for p in sorted((D/'geometry').glob('*.stl')):
 n=p.stem
 src=obs['Wire Rocker' if n.endswith('lead') else 'Bay bridge']
 b.ops.wm.stl_import(filepath=str(p),use_scene_unit=False)
 o=b.context.object;o.name=n;o.parent=src.parent
 for col in list(o.users_collection):col.objects.unlink(o)
 src.users_collection[0].objects.link(o)
 o.data.materials.append(mat(n,colors[n]))
 if n.endswith('lead'):
  for frame,hide in [(1,False),(2,True)]:
   o.hide_render=hide;o.hide_viewport=hide;o.keyframe_insert('hide_viewport',frame=frame);o.keyframe_insert('hide_render',frame=frame)
for n in ['Wire Rocker','A8 Bus adapter','Bay bridge']:b.data.objects.remove(obs[n],do_unlink=True)
s.frame_set(1)
s.render.use_stamp=False
b.data.texts['START HERE'].write('\nV8.5 prototype. Search 85 for the bridge, signal board, pad and routes. No header pins. Disconnect and park logic lead before pack removal. No actuator power circuit modeled. See V8.5/README.md.')
b.ops.wm.save_as_mainfile(filepath=str(D/'Marc-V8.5.blend'))
cam=s.camera;cam.animation_data_clear();cam.data.animation_data_clear()
s.cycles.samples=7;s.render.resolution_x=1200;s.render.resolution_y=860
def shot(n,names,eye,target,width):
 for obj in s.objects:
  if obj.type=='MESH':
   obj.animation_data_clear();obj.hide_render=obj.name not in names
 cam.location=eye;cam.rotation_euler=(Vector(target)-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=width
 s.render.filepath=str(D/(n+'.png'));b.ops.render.render(write_still=True)
parts=['85 bridge','85 shifter','85 insulator']
shot('Routing',list(colors)+['A8 Tub','A8 Pack','A8 Drive BEC','A8 S3 Zero','A8 Zero clearance','A8 Driver','A8 IMU','R ST3215','R bus','Pack bridge','Wire Logic','Plane'],(149,-98,378),(53,2,1),178)
for n,z in [('85 shifter',-12),('85 insulator',-6)]:obs[n].location.z+=z
light=b.data.lights.new('Detail key','AREA')
light.energy=145000;light.shape='DISK';light.size=80
o=b.data.objects.new('Detail key',light);s.collection.objects.link(o)
o.location=(120,4,-54);o.rotation_euler=(Vector((86,22,12))-o.location).to_track_quat('-Z','Y').to_euler()
shot('Bridge',parts,(154,45,-105),(86,19,11),59)
