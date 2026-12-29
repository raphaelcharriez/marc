import bpy as b
from pathlib import Path
from mathutils import Vector
s=b.context.scene;cam=s.camera;base=Path(__file__).resolve().parent
def shot(n,p,t,width):
 cam.location=p;cam.rotation_euler=(Vector(t)-cam.location).to_track_quat('-Z','Y').to_euler()
 cam.data.ortho_scale=width;s.render.filepath=str(base/(n+'.png'));b.ops.render.render(write_still=True)
for name,col,power in [('LED',(1,.26,.008,1),3),('Opal',(1,.55,.15,1),1.5)]:
 m=b.data.materials[name].node_tree.nodes.get('Principled BSDF')
 m.inputs['Emission Color'].default_value=col;m.inputs['Emission Strength'].default_value=power
s.world.color=(.86,.76,.64)
s.render.resolution_x=1500;s.render.resolution_y=1200
shot('Ivory',(-580,338,155),(13,0,62),328)
for o in s.objects:
 if o.users_collection[0].name[:2] in ('01','02','03') or o.name in ('26_cowl','14_deck','S3','IMU','DRV'):o.hide_render=True
shot('UnderDeck',(-100,-60,660),(30,0,0),342)
