import bpy as b
from pathlib import Path
from mathutils import Vector
base=Path(__file__).resolve().parent
s=b.context.scene;cam=s.camera
def shot(n,p,t,w):
 cam.location=p;cam.rotation_euler=(Vector(t)-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=w
 s.render.filepath=str(base/(n+'.png'));b.ops.render.render(write_still=True)
for o in s.objects:
 if o.type not in ('MESH','CURVE') or o.name=='Plane':continue
 n=o.name
 o.hide_render=not n.startswith(('27_','28_','29_','6805','shim','26_'))
 if n.startswith('27_'):o.location.z+=24
 if n.startswith('28_'):o.location.z+=47
 if n.startswith('6805'):o.location.z+=13
 if n.startswith('shim'):o.location.z+=6
shot('Neck',(-260,207,169),(7,0,38),207)
for o in s.objects:
 if o.type not in ('MESH','CURVE') or o.name=='Plane':continue
 n=o.name;o.hide_render=not (n.startswith('R ') and o.users_collection[0].name.endswith('rocker'))
 if n.startswith('R Medallion'):o.location.y+=69
 if n.startswith('R PanelScrew'):o.location.y+=44
 if n=='R 08_cover':o.location.y+=22
shot('Hub',(-195,375,130),(31,110,0),242)
