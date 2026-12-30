"""Blender 5.2. Start from ../V8.5/Marc-V8.5.blend."""
import bpy as b
from pathlib import Path
from mathutils import Vector
D=Path(__file__).resolve().parent
s=b.context.scene
s.frame_set(1)
obs=b.data.objects
def mat(n,c):
 m=b.data.materials.new(n);m.use_nodes=True;m.diffuse_color=(*c,1);m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(*c,1);return m
for p in sorted((D/'geometry').glob('*.stl')):
 n=p.stem
 src=obs.get(n) or obs['A8 Tie']
 b.ops.wm.stl_import(filepath=str(p),use_scene_unit=False)
 o=b.context.object;o.parent=src.parent
 for col in list(o.users_collection):col.objects.unlink(o)
 src.users_collection[0].objects.link(o)
 o.data.materials.append(mat(n,(.9,.25,.03) if 'clamp' in n or n=='R horn' else (.025,.38,.39)) if 'Guard' not in n else src.active_material)
 if n in obs and obs[n]!=o:b.data.objects.remove(obs[n],do_unlink=True)
 o.name=n
s.frame_set(1)
s.render.use_stamp=False
b.data.texts['START HERE'].write('\nV8.6 keyed beam with clamp proxies. Horn is a target template only. Case holes and screws unverified. See V8.6 README before printing.')
b.ops.wm.save_as_mainfile(filepath=str(D/'Marc-V8.6.blend'))
cam=s.camera;cam.animation_data_clear();cam.data.animation_data_clear()
s.cycles.samples=7;s.render.resolution_x=1200;s.render.resolution_y=860
def shot(n,names,eye,target,width):
 for obj in s.objects:
  if obj.type=='MESH':
   obj.animation_data_clear();obj.hide_render=obj.name not in names
 cam.location=eye;cam.rotation_euler=(Vector(target)-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=width
 s.render.filepath=str(D/(n+'.png'));b.ops.render.render(write_still=True)
shot('Coupling',['A8 Tie','R inner','L inner','R ST3215','R 6804','R 11_boss','R horn','R 12_backer','Plane']+[o.name for o in s.objects if 'clamp' in o.name],(-216,154,208),(10,0,0),294)
parts=['R ST3215','R horn','R 12_backer','R 11_boss']+['R horn_screw'+str(i) for i in range(4)]
for n,y in zip(parts,[0,13,25,38,50,50,50,50]):obs[n].location.y+=y
shot('Horn',parts,(-42,184,65),(34,72,0),118)
import numpy as np
b.ops.wm.open_mainfile(filepath=str(D/'Marc-V8.6.blend'))
b.context.scene.frame_set(1)
old=np.load(D/'neutral.npz')
for o in b.context.scene.objects:
 if o.type!='MESH':continue
 p=D/'geometry'/(o.name+'.stl')
 a=np.empty((len(o.data.vertices),3),'f')
 o.data.vertices.foreach_get('co',a.ravel())
 m=np.array(o.matrix_world)
 a=a@m[:3,:3].T+m[:3,3]
 if p.exists():
  raw=p.read_bytes()
  expected=np.ndarray(((len(raw)-84)//50,3,3),dtype='<f4',buffer=raw,offset=96,strides=(50,12,4)).reshape(-1,3)
  assert np.allclose([a.min(0),a.max(0)],[expected.min(0),expected.max(0)],atol=.0001),o.name
 else:assert np.allclose(a,old[o.name+'-v'],atol=.0001),o.name
print('Neutral placements verified')
