import bpy as b,numpy as np,json
s=b.context.scene;s.frame_set(1);data={}
for o in s.objects:
 if o.type!='MESH' or o.name=='Plane':continue
 v=np.array([list(o.matrix_world@p.co) for p in o.data.vertices]);o.data.calc_loop_triangles()
 data[o.name]=[o.users_collection[0].name,list(v.min(0)),list(v.max(0))]
 np.savez('mesh/'+o.name,v=v,t=np.array([p.vertices[:] for p in o.data.loop_triangles]))
json.dump(data,open('bounds.json','w'))
