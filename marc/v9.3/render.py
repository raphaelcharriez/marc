from pathlib import Path
import bpy as b
from mathutils import Vector
D=Path(__file__).resolve().parent
s=b.context.scene
s.frame_set(1)
obs=b.data.objects
cam=s.camera;cam.animation_data_clear();cam.data.animation_data_clear()
s.cycles.samples=8;s.render.resolution_x=1280;s.render.resolution_y=900;s.render.resolution_percentage=100
def shot(name,offsets,target,width,eye=(-250,315,190),custom=None):
 for o in s.objects:
  if o.type!='MESH':continue
  o.animation_data_clear()
  k=o.parent.name[:2] if o.parent else ''
  o.hide_render=k not in offsets or 'gauge' in o.name.lower()
  if not o.hide_render:
   o.location=pos[o.name]+Vector(offsets[k])
   if custom:custom(o)
 cam.location=Vector(target)+Vector(eye);cam.rotation_euler=(Vector(target)-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=width
 s.render.filepath=str(D/(name+'.png'));b.ops.render.render(write_still=True)
pos={o.name:o.location.copy() for o in s.objects}
Z=(0,0,0)
shot('Base',{'01':(0,-51,0),'02':(0,51,0),'03':(0,0,72),'04':Z},(15,0,20),462)
shot('Deck',{'04':Z,'05':(0,0,47),'06':(0,0,88),'07':(0,0,143),'08':(0,0,180)},(18,0,98),461)
shot('Head',{'09':Z,'10':(-52,0,0),'11':(-108,0,0),'12':(52,0,0)},(-32,0,94),345,(-230,340,135))
def wheel(o):
 y=o.matrix_world.translation.y
 v=[(o.matrix_world@Vector(p)).y for p in o.bound_box]
 o.location.y+=(sum(v)/8-72)*1.95
shot('Wheel',{'02':Z},(30,112,0),411,(-150,260,160),wheel)
shot('Marc',{f'{i:02}':Z for i in range(1,13)},(12,0,65),375,(-340,205,116))
