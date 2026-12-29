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
for o in list(s.objects):
 n=o.name
 if n.startswith(('Rspring','Lspring','CG ','Sprung','Wire ','Servo regulator','14_','15_','16_','17_','26_','Bolt_','Nut_','TrayBolt','Power_')) or n in ('S3','IMU','DRV'):b.data.objects.remove(o,do_unlink=True);continue
 if n[:2] in ['R ','L ']:
  p=n[2:]
  if p.startswith(('10_carrier','guide','lower','spacer','spring','stop','bolt5','nut5')) or n.startswith(('L ST','L servo','L case','L bus','L horn')):b.data.objects.remove(o,do_unlink=True);continue
  if p.startswith(('10_','13_','6804','keeper','case','bus','ST','servo')):
   if p=='ST3215':o.data.materials[0]=gold
   sort(o,'04   Pitch drive and carriers',pitch)
  else:sort(o,'05   Fixed frame • '+n[0])
 elif o.type in ['MESH','CURVE'] and n!='Plane':
  if n.startswith(('27','28','6805','shim','Tongue')):sort(o,'02   Neck',pitch)
  else:sort(o,'01   S23 head',yaw)
for path in sorted((D/'concept').glob('*.stl')):
 n=path.stem
 b.ops.wm.stl_import(filepath=str(path),use_scene_unit=False)
 o=b.context.object;o.name='A8 '+n
 color=iv if n.startswith('Guard') or n in ('Tub','Lid') else teal if n=='Tie' else gold if 'pad' in n or n=='Retainer' else blue if n=='Pack' else sea if n.startswith(('Cradle','Power bay','Shelf')) else board if n in ('Feather','Driver','IMU','Bus adapter') else carbon
 o.data.materials.append(color);be=o.modifiers.new('Edge','BEVEL');be.width=.22;be.segments=3
 o.modifiers.new('Normals','WEIGHTED_NORMAL')
 if n.startswith('Guard') or n in ('Tie','Retainer'):sort(o,'06   Fixed • crossmember and passive retainer')
 else:sort(o,'03   Tub and lid' if n in ['Tub','Lid'] else '07   Packaging placeholders',pitch)
for path in sorted((D/'revised').glob('*.stl')):
 n=path.stem
 for dest in [n,'A8 '+n,'R '+n,'L '+n]:
  o=b.data.objects.get(dest)
  if not o:continue
  b.ops.wm.stl_import(filepath=str(path),use_scene_unit=False)
  tmp=b.context.object;col=o.active_material
  o.data=tmp.data;o.data.materials.append(col);b.data.objects.remove(tmp,do_unlink=True)
  o['Revision']='V8.1A.1'
  print('replace',dest,tuple(o.scale))
for c in list(b.data.collections):
 if not c.objects and not c.children:b.data.collections.remove(c)
for f,d,y in [(1,0,0),(24,-5,18),(48,6,-15),(68,-3,0),(77,3,6),(86,-3,-6),(95,3,4),(121,0,0)]:
 pitch.rotation_euler.y=radians(-d);yaw.rotation_euler.z=radians(y)
 for o in [pitch,yaw]:o.keyframe_insert(data_path='rotation_euler',frame=f)
for f,n in [(1,'Neutral'),(24,'Listen'),(48,'Bow'),(68,'Giggle')]:s.timeline_markers.new(n,frame=f)
import json
for f,(r,y) in enumerate(json.loads((D/'Popcorn.json').read_text())):
 pitch.rotation_euler.y=r;yaw.rotation_euler.z=y
 for o in [pitch,yaw]:o.keyframe_insert(data_path='rotation_euler',frame=122+f)
s.timeline_markers.new('Popcorn • 50 Hz sample, slow study',frame=122)
s.frame_set(1)
for area in b.context.screen.areas:
 if area.type=='VIEW_3D':
  area.spaces.active.overlay.show_overlays=False;area.spaces.active.region_3d.view_perspective='CAMERA';area.spaces.active.shading.color_type='MATERIAL'
def camera(pos,focus,size):
 cam.location=pos;cam.rotation_euler=(Vector(focus)-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=size
camera((-610,390,160),(17,0,63),306)
b.context.view_layer.objects.active=pitch;b.ops.object.select_all(action='DESELECT');pitch.select_set(True)
for ob in s.objects:
 if ob.name.startswith('Eye '):
  k=ob.active_material.node_tree.nodes['Principled BSDF'].inputs
  k['Emission Color'].default_value=(1,.32,.007,1);k['Emission Strength'].default_value=2.25
 if ob.name.startswith('Ear'):
  k=ob.active_material.node_tree.nodes['Principled BSDF'].inputs
  k['Emission Color'].default_value=(1,.53,.16,1);k['Emission Strength'].default_value=1.25
s.render.filepath='//Preview.png'
note=b.data.texts.new('START HERE');note.write('Marc V8.1A.1 • design study in mm. Press Space to preview illustrative poses, not hardware commands. Frame 1 neutral. 122–271 slow replay of yaw and hinge only from discovery 529. Hide 01, 02, 07 and the lid to see the pitch assembly. Carrier housings are integrated into A8 Tub. Cross tube requires a fitted joint. Gold ST3215 case rides with tub, horn fixed to R bar. L side passive. Teal tie between rails. Redesign fasteners, retention and wiring before printing. Board solids are layout estimates.')
b.ops.wm.save_as_mainfile(filepath=str(D/'Marc-V8.1A.1.blend'))
def render(n):
 s.render.filepath=str(D/(n+'.png'));b.ops.render.render(write_still=True)
render('Marc')
s.frame_set(48);camera((-320,550,131),(28,0,65),313);render('Bow')

s.frame_set(1)
def only(names):
 for o in s.objects:
  if o.type in ('MESH','CURVE') and o.name!='Plane':o.hide_render=not o.name.startswith(tuple(names))
only(['A8 Tub','A8 Tie','R ST','R servo','R case','R horn','L 11','R 11','R 6804','L 6804','A8 Retainer','L inner','R inner','R 13','L 13'])
camera((-210,-365,450),(26,0,1),224);render('Pivot')
only(['R inner','R core','R rear','R 624','R bridge','R motor','R gearbox','R hub','R disc','R rim','R 11','A8 Tie'])
camera((-105,-540,245),(34,61,0),221);render('Spokes')
only(['R inner','A8 Tie','R motor','R gearbox','R 11'])
camera((-310,-300,370),(-11,58,0),108);render('Socket')
only(['20_bezel','22_frame','23_back'])
for n,x in [('20_bezel',-45),('23_back',46)]:b.data.objects[n].location.x+=x
camera((460,275,270),(-3,0,92),295);render('Head')
