import bpy as b
from mathutils import Vector
s=b.context.scene
print(s.render.engine,s.render.resolution_x,s.cycles.samples,s.camera.location,s.camera.data.ortho_scale)
for o in s.objects:
 if o.type=='MESH':
  v=[o.matrix_world@Vector(p) for p in o.bound_box]
  print(o.name,*[round(f(a),1) for a in zip(*v) for f in [min,max]],o.hide_render)
