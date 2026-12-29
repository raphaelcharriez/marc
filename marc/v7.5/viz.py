import bpy as b
from pathlib import Path
from mathutils import Vector
base=Path(__file__).resolve().parent
s=b.context.scene;cam=s.camera
def mat(n,col):
 m=b.data.materials.new(n);m.use_nodes=True;m.diffuse_color=(*col,1);m.node_tree.nodes.get('Principled BSDF').inputs['Base Color'].default_value=m.diffuse_color;return m
orange=mat('Regulated 8.4 V',(.99,.3,.034))
b.ops.wm.stl_import(filepath=str(base/'analysis/Regulator.stl'),use_scene_unit=False)
o=b.context.object;o.name='Servo regulator • 30603003 • fit gauge only';o.data.materials.append(orange)
o.modifiers.new('Corner','BEVEL').width=.4
for name,pos in [('CG • estimated • neutral',(16.74,.77,26.70)),('Sprung CG • estimated',(6.32,1.25,43.19))]:
 b.ops.object.empty_add(type='SPHERE',location=pos);b.context.object.name=name;b.context.object.empty_display_size=4
s.render.filepath='//Preview.png'
b.ops.wm.save_as_mainfile(filepath=str(base/'Marc-V7.5.blend'))
for ob in s.objects:
 if ob.type in ('MESH','CURVE') and ob!=o and not ob.name.startswith(('Plane','Power_Carrier','Power_UBEC','Power_Adapter','Power_Latch','Power_Grommet','Power_Button','26_cowl','Bolt_')):ob.hide_render=True
 if ob.name.startswith('Bolt_') and not ob.name.endswith('_2'):ob.hide_render=True
cam.location=(440,202,160);cam.rotation_euler=(Vector((69,0,3))-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=174
s.render.filepath=str(base/'Power.png');b.ops.render.render(write_still=True)
