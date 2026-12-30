import bpy,numpy as np
from pathlib import Path
d=Path(__file__).resolve().parent
bpy.ops.wm.open_mainfile(filepath=str(d.parent/'V8.5/Marc-V8.5.blend'))
s=bpy.context.scene
s.frame_set(1)
out={}
for o in s.objects:
 if o.type!='MESH':continue
 m=o.data
 a=np.empty((len(m.vertices),3),'f')
 m.vertices.foreach_get('co',a.ravel())
 mat=np.array(o.matrix_world)
 a=a@mat[:3,:3].T+mat[:3,3]
 t=np.empty((len(m.loop_triangles),3),'i')
 m.loop_triangles.foreach_get('vertices',t.ravel())
 out[o.name+'-v']=a
 out[o.name+'-t']=t
 if 'clamp' in o.name or o.name in ['A8 Tie','R inner','R horn','A8 Tub']:print(o.name,a.min(0),a.max(0))
np.savez(d/'neutral.npz',**out)
