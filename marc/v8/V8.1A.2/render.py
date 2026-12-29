import bpy as b
from pathlib import Path
from mathutils import Vector
from math import radians
D=Path(__file__).parent;s=b.context.scene;cam=s.camera
s.render.resolution_x=1320;s.render.resolution_y=1080;s.render.resolution_percentage=100;s.cycles.samples=10;s.render.use_persistent_data=True
s.render.fps=30;s.frame_start=1;s.frame_end=271;s.render.image_settings.file_format='PNG'
def empty(name,loc):
 o=b.data.objects.new(name,None);s.collection.objects.link(o);o.location=loc;o.empty_display_size=13;return o
pitch=empty('A • Pitch | Y axis • ±6° study',(28,0,0));yaw=empty('B • Gaze | Z axis • ±25°',(-2,0,34))
def join(o,par):
 o.parent=par;o.matrix_parent_inverse=par.matrix_world.inverted()
b.context.view_layer.update();join(yaw,pitch)
groups={}
def sort(o,name,par=None):
 if name not in groups:
  groups[name]=b.data.collections.new(name);s.collection.children.link(groups[name])
 for c in list(o.users_collection):c.objects.unlink(o)
 groups[name].objects.link(o)
 if par:join(o,par)
def mat(name,rgb,m=0):
 a=b.data.materials.new(name);a.use_nodes=True;a.diffuse_color=(*rgb,1);k=a.node_tree.nodes['Principled BSDF'].inputs;k['Base Color'].default_value=a.diffuse_color;k['Metallic'].default_value=m;k['Roughness'].default_value=.38;return a
gold=mat('Amber | actuator',(.92,.31,.042),.32);teal=mat('Anodized | shared frame',(.035,.39,.39),.5);sea=mat('Carrier | moss',(.16,.38,.32));board=mat('Circuit',(.021,.20,.125));carbon=mat('Housing',(.025,.048,.067));blue=mat('Cell',(.05,.23,.47));iv=b.data.materials['ivory']
import json
b.data.objects.remove(yaw,do_unlink=True)
for o in list(s.objects):
 if (o.type in ('MESH','CURVE') and o.name!='Plane') or (o.type=='EMPTY' and o!=pitch):b.data.objects.remove(o,do_unlink=True)
for c in list(b.data.collections):
 if not c.objects and not c.children:b.data.collections.remove(c)
metal=mat('Steel',(.48,.5,.54),.72);red=mat('Limits',(.9,.12,.05))
moving,fixed,prints=json.loads((D/'groups.json').read_text())
obs={}
for n in moving+fixed:
 b.ops.wm.stl_import(filepath=str(D/'scene'/(n+'.stl')),use_scene_unit=False)
 o=b.context.object;o.name=n;obs[n]=o
 m=iv if n in prints else metal
 if n.endswith(('bearing','cap','hub','boss','flange','backer','servo')):m=gold
 if n.endswith(('rail','keeper')):m=sea
 if n in ['crossmember','R_horn']:m=teal
 if n.endswith(('roller','pin')):m=red
 if n in ['R_tail','R_connector']:m=carbon
 o.data.materials.append(m);o.modifiers.new('Finish','BEVEL').width=.13;o.modifiers.new('Normals','WEIGHTED_NORMAL')
 sort(o,('01 • Moving' if n in moving else '02 • Fixed')+(' / print' if n in prints else ' / hardware'),pitch if n in moving else None)
def aim(pos,focus,size):
 cam.location=pos;cam.rotation_euler=(Vector(focus)-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=size
def render(n):
 s.render.filepath=str(D/(n+'.png'));b.ops.render.render(write_still=True)
s.render.resolution_x=1152;s.render.resolution_y=880;s.cycles.samples=7;s.frame_end=97
for f,d in [(1,0),(25,-6),(49,0),(73,6),(97,0)]:
 pitch.rotation_euler.y=radians(d);pitch.keyframe_insert(data_path='rotation_euler',frame=f)
s.frame_set(1);aim((-354,280,256),(27,0,0),274)
for area in b.context.screen.areas:
 if area.type=='VIEW_3D':
  area.spaces.active.overlay.show_overlays=False;area.spaces.active.region_3d.view_perspective='CAMERA';area.spaces.active.shading.color_type='MATERIAL'
b.ops.object.select_all(action='DESELECT');pitch.select_set(True);b.context.view_layer.objects.active=pitch
s.render.filepath='//Bench.png'
b.ops.wm.save_as_mainfile(filepath=str(D/'Marc-V8.1A.2.blend'))
render('Bench')
for n,o in obs.items():
 if n=='deck' or 'deckbolt' in n:o.hide_render=True
aim((290,-230,510),(27,0,0),245);render('Open')
for n,o in obs.items():
 o.hide_render=not (n.startswith('R_') or n=='crossmember')
 if n=='R_cap':o.location.z+=9
 if n.startswith(('R_pin','R_clamp')):o.location.z+=12
 if n=='crossmember':o.location.z+=4
aim((-130,-173,143),(-28,62,9),82);render('Lock')
for n,o in obs.items():
 o.location=(0,0,0);o.hide_render=not n.startswith('L_') or n.startswith(('L_deck','L_stop','L_roller'))
 if n=='L_retention':o.location.y+=39
 if n=='L_flange':o.location.y+=24
 if n=='L_hub':o.location.y-=22
 if n in ['L_rail','L_washer']:o.location.y-=38
 if n.startswith(('L_clamp','L_pin','L_cap','L_deck')):o.hide_render=True
 if 'keeper' in n:o.location.y-=13
 if 'bearing' in n:o.location.y-=6
aim((178,93,122),(28,-63,0),170);render('Passive')
for n,o in obs.items():
 o.location=(0,0,0);o.hide_render=not n.startswith('R_') or n.startswith(('R_rail','R_clamp','R_pin','R_hornbolt','R_deck','R_roller','R_stop'))
 if n in ['R_cap']:o.hide_render=True
 if n=='R_boss':o.location.y+=32
 if n=='R_backer':o.location.y+=24
 if n=='R_horn':o.location.y+=20
 if n.startswith(('R_keeper','R_casebolt')):o.location.y+=10
 if n=='R_bearing':o.location.y+=4
 if n in ['R_servo','R_connector','R_tail']:o.location.y-=15
aim((-149,243,120),(35,52,0),176);render('Servo')
for n,o in obs.items():
 o.location=(0,0,0);o.hide_render=not n.startswith('L_') or n=='L_rail' or 'deck' in n
s.frame_set(73);aim((95,-296,70),(65,-60,0),70);render('Stop')
