from pathlib import Path
import bpy as b
from mathutils import Vector
D=Path(__file__).resolve().parent
s=b.context.scene;s.frame_set(1);objects=b.data.objects
def material(name,c):
 m=b.data.materials.new(name);m.use_nodes=True;m.diffuse_color=(*c,1);m.node_tree.nodes.get('Principled BSDF').inputs['Base Color'].default_value=(*c,1);return m
slate=material('S22 graphite',(.05,.075,.09))
orange=material('USB clearance',(.95,.32,.03))
foam=material('Compliant pad',(.06,.4,.38))
for p in sorted((D/'parts').glob('*.stl')):
 n=p.stem;old=objects.get(n);src=old if old else objects['S23']
 parent=src.parent;coll=src.users_collection[0];m=src.active_material
 if old:b.data.objects.remove(old,do_unlink=True)
 b.ops.wm.stl_import(filepath=str(p),use_scene_unit=False)
 o=b.context.object;o.name=n
 for c in list(o.users_collection):c.objects.unlink(o)
 coll.objects.link(o);o.parent=parent
 o.data.materials.append(foam if n.startswith('Pad') else orange if n.startswith('USB') else slate if n.startswith('S22 ') else m)
 if n=='USB gauge':o.hide_render=True;o.hide_viewport=True
for name in ['S23','camera-1','camera0','camera1']:b.data.objects.remove(objects[name],do_unlink=True)
for i in range(3):
 b.ops.mesh.primitive_cylinder_add(vertices=64,radius=5.65,depth=.08,location=(-25.55,35+i*14.5,115.4),rotation=(0,1.57079633,0))
 o=b.context.object;o.name='Optics illustration '+str(i);o.parent=objects['S22'].parent;o.data.materials.append(objects['21_mask'].active_material)
 for c in list(o.users_collection):c.objects.unlink(o)
 objects['S22'].users_collection[0].objects.link(o)
t=b.data.texts['START HERE'];t.clear();t.write('MARC / V8.4 S22 fit study • millimetres. Frame 1 assembled, 61 exploded, 121 head service. USB gauge hidden by default. Teal pads represent fitted thickness. Lens circles illustrative. Camera island, buttons, optics and plug are provisional. See S22/README.md before printing.')
s.render.use_stamp=False;s.render.use_stamp_filename=False;s.render.image_settings.file_format='PNG'
b.ops.wm.save_as_mainfile(filepath=str(D/'Marc-S22.blend'))
cam=s.camera;cam.animation_data_clear();cam.data.animation_data_clear()
s.cycles.samples=6;s.render.resolution_x=1200;s.render.resolution_y=900
def shot(name,pos,target,size):
 cam.location=pos;cam.rotation_euler=(Vector(target)-Vector(pos)).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=size
 s.render.filepath=str(D/(name+'.png'));b.ops.render.render(write_still=True)
shot('Marc',(-570,-375,290),(12,0,61),319)
for o in s.objects:
 if o.type=="MESH":o.animation_data_clear();o.hide_render=o.name!='USB gauge' and not (o.parent and o.parent.name[:2] in ['10','11'])
shot('Retention',(380,-209,253),(-35,-9,92),239)
shot('Access',(-253,-350,155),(-36,-52,90),183)
