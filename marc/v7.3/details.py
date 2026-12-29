from pathlib import Path
import bpy as b
from mathutils import Vector
base=Path(__file__).resolve().parent
s=b.context.scene;cam=s.camera
for o in s.objects:
 if o.type=='CURVE':o.hide_render=True
 if o.name=='Power_Fuse':o.data.materials[0]=b.data.objects['Power_XT30'].active_material
 if o.name=='S3':o.location.z+=22
 if o.name=='Power_Alarm':o.data.materials[0]=b.data.objects['Power_UBEC'].active_material
def aim(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat("-Z","Y").to_euler()
parts={o.name:o for o in s.objects if o.type=='MESH' and o.name!='Plane'}
src=(base/'build.py').read_text()
exec(src[src.index('def shot('):src.index('for col,pig')])
parts['Power_Hood'].hide_render=True;parts['Power_Leads'].hide_render=True
exec(src[src.index("shot('Power'"):])
