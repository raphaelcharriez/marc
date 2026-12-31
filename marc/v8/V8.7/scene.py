"""Blender 5.2. Start from ../V8.6/Marc-V8.6.blend."""
import bpy as b
from pathlib import Path
from mathutils import Vector
D=Path(__file__).resolve().parent
s=b.context.scene
s.frame_set(1)
obs=b.data.objects
def mat(n,c):
 m=b.data.materials.new(n);m.use_nodes=True;m.diffuse_color=(*c,1);m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(*c,1);return m
refs={n:(obs[n].parent,obs[n].users_collection[0]) for n in ['R ST3215','R horn','R 11_boss']}
parts=[]
for p in sorted((D/'geometry').glob('*.stl')):
 n=p.stem
 parts.append(n)
 src=refs['R horn' if n.startswith('R 87') else 'R ST3215']
 b.ops.wm.stl_import(filepath=str(p),use_scene_unit=False)
 o=b.context.object;o.parent=src[0]
 for col in list(o.users_collection):col.objects.unlink(o)
 src[1].objects.link(o)
 color=(.02,.38,.4) if n.endswith(('tray','hub')) or 'bar' in n else (.98,.28,.035) if n.endswith(('disc','horn')) or 'strap' in n else (.09,.12,.16) if n.startswith('R ST') else (.46,.51,.58)
 o.data.materials.append(mat(n,color))
 if n in obs and obs[n]!=o:b.data.objects.remove(obs[n],do_unlink=True)
 o.name=n
for o in list(s.objects):
 if o.name.startswith(('R case_screw','R horn_screw')) or o.name in ['R 11_boss','R 12_backer','R horn']:b.data.objects.remove(o,do_unlink=True)
s.frame_set(1)
s.render.use_stamp=False
b.data.texts['START HERE'].write('\nV8.7 dry-fit cassette. Search 87. P14 split hub, two bands and underside clamps. CAD only. Read V8.7 README before assembly.')
b.ops.wm.save_as_mainfile(filepath=str(D/'Marc-V8.7.blend'))
cam=s.camera;cam.animation_data_clear();cam.data.animation_data_clear()
s.cycles.samples=7;s.render.resolution_x=1200;s.render.resolution_y=860
def shot(n,names,eye,target,width):
 for obj in s.objects:
  if obj.type=='MESH':
   obj.animation_data_clear();obj.hide_render=obj.name not in names
 cam.location=eye;cam.rotation_euler=(Vector(target)-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=width
 s.render.filepath=str(D/(n+'.png'));b.ops.render.render(write_still=True)
deck=[n for n in parts if not n.startswith('R 87')]
drive=[n for n in parts if n.startswith('R 87')]
shot('Cradle',parts+[ 'R 6804'],(117,133,78),(39,39,-4),97)
for n in deck:
 if 'bolt' in n:obs[n].location.z-=22
 elif 'bar' in n:obs[n].location.z-=12
 elif 'tray' not in n:obs[n].location.z+=16
shot('Tray',deck,(112,88,49),(39,33,-5),119)
for n in drive:
 obs[n].location.y+=(-18 if 'horn' in n else -8 if 'disc' in n else 12 if 'drive' in n else 26 if 'rail' in n else 0)
shot('Adapter',drive,(-55,138,55),(28,68,0),80)
import numpy as np
b.ops.wm.open_mainfile(filepath=str(D/'Marc-V8.7.blend'))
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
