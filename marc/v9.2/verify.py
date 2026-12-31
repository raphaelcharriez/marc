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
old=capture(D.parent/'v8/V8.9/Marc-V8.9.blend')
new=capture(D/'Marc-V9.2.blend')
assert old.keys()==new.keys()
assert {k for k in old if old[k]!=new[k]}=={'A8 Tie','A8 Tub'}
print(len(old)-2,'unchanged')
