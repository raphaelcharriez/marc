"""Blender background verification. Compare every inherited mesh at neutral."""
import bpy,hashlib,array
from pathlib import Path
D=Path(__file__).resolve().parent
def capture(file):
 bpy.ops.wm.open_mainfile(filepath=str(file))
 scene=bpy.context.scene
 scene.frame_set(1)
 out={}
 for obj in scene.objects:
  if obj.type!='MESH':continue
  a=array.array('f',[0.])* (3*len(obj.data.vertices))
  obj.data.vertices.foreach_get('co',a)
  h=hashlib.sha256(a.tobytes())
  t=array.array('i',[0])*len(obj.data.loops)
  obj.data.loops.foreach_get('vertex_index',t)
  h.update(t.tobytes())
  out[obj.name]=(h.hexdigest(),tuple(tuple(r) for r in obj.matrix_world))
 return out
old=capture(D.parent/'S22/Marc-S22.blend')
new=capture(D/'Marc-V8.5.blend')
assert old.keys()-new.keys()=={'Bay bridge','A8 Bus adapter','Wire Rocker'}
assert new.keys()-old.keys()=={'85 bridge','85 insulator','85 shifter','85 logic lead','85 rocker lead'}
shared=old.keys()&new.keys()
changed=[n for n in shared if old[n]!=new[n]]
assert not changed,changed
assert 'A8 Pack' in shared
print('Verified unchanged meshes:',len(shared))
