"""Run python views.py, then blender -b -t 5 -P views.py"""
from pathlib import Path
import json
temp=Path('.views.json')
try:import bpy as b
except ImportError:
 from build import *
 scenes=[]
 for parts in [[(p[i].translate((x,y,0)),c) for i,x,y,c in [(1,0,2,2),(2,21,6,1),(3,36,0,0),(6,7,-23,0)]],[(g[n],c) for n,c in [('A8 Tub',0),('A8 Pack',2),('Saddle',1),('Jack',3),('Fuse',1),('Drive',2),('Logic',3),('Buck shelf',0),('Switch rear',1)]],[(g[n],c) for n,c in [('A8 Tub',0),('A8 Shelf',0),('Feather',2),('Switch rear',1),('85 bridge',3),('A8 IMU',2),('A8 Driver',2)]]]:
  scenes.append([(a.to_mesh().vert_properties[:,:3].tolist(),a.to_mesh().tri_verts.tolist(),c) for a,c in parts])
 temp.write_text(json.dumps(scenes));exit()
from mathutils import Vector
for parts,(tag,eye,center,w) in zip(json.loads(temp.read_text()),[('Fit',(53,-140,158),(42,5,2),148),('Power',(112,-152,340),(32,0,0),252),('Deck',(260,-106,222),(35,0,0),240)]):
 b.ops.wm.read_factory_settings(use_empty=True)
 s=b.context.scene;s.render.engine='CYCLES';s.cycles.samples=6;s.render.resolution_x=1050;s.render.resolution_y=740;s.render.resolution_percentage=100
 s.world=b.data.worlds.new('world');s.world.color=(.45,.49,.52)
 for verts,tris,i in parts:
  m=b.data.meshes.new('mesh');m.from_pydata(verts,[],tris);o=b.data.objects.new('part',m);s.collection.objects.link(o)
  mat=b.data.materials.new('finish');mat.diffuse_color=(*[(.93,.85,.68),(.99,.28,.03),(.02,.37,.42),(.14,.16,.23)][i],1);mat.use_nodes=True;mat.node_tree.nodes.get("Principled BSDF").inputs["Base Color"].default_value=mat.diffuse_color;m.materials.append(mat)
  mod=o.modifiers.new('fillet','BEVEL');mod.width=.23;mod.segments=3
 b.ops.mesh.primitive_plane_add(size=4000,location=(0,0,-.03 if tag=='Fit' else -19.1))
 mat=b.data.materials.new('base');mat.diffuse_color=(.065,.093,.13,1);mat.use_nodes=True;mat.node_tree.nodes.get("Principled BSDF").inputs["Base Color"].default_value=mat.diffuse_color;b.context.object.data.materials.append(mat)
 b.ops.object.light_add(type='AREA',location=(-42,-45,180));b.context.object.data.energy=550000;b.context.object.data.shape='DISK';b.context.object.data.size=115
 b.ops.object.camera_add(location=eye);s.camera=b.context.object;s.camera.rotation_euler=(Vector(center)-Vector(eye)).to_track_quat('-Z','Y').to_euler();s.camera.data.type='ORTHO';s.camera.data.ortho_scale=w
 s.render.filepath=str(Path(tag+'.png').resolve());b.ops.render.render(write_still=True)
temp.unlink()
