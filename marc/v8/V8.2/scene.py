import bpy as b,csv
from mathutils import Vector,Matrix
from pathlib import Path
D=Path(__file__).parent;s=b.context.scene;s.frame_set(1);cam=s.camera
s.timeline_markers.clear()
for o in list(s.objects):
 if o.type=='MESH' and o.name!='Plane':
  m=o.matrix_world.copy();o.parent=None;o.matrix_world=m
for o in list(s.objects):
 if o.type=='EMPTY':b.data.objects.remove(o,do_unlink=True)
for t in list(b.data.texts):b.data.texts.remove(t)
teal=b.data.objects['A8 Tie'].active_material
for p in sorted((D/'revised').glob('*.stl')):
 old=b.data.objects.get(p.stem);mat=old.active_material if old else b.data.objects['R hubbolt0'].active_material
 if old:b.data.objects.remove(old,do_unlink=True)
 b.ops.wm.stl_import(filepath=str(p),use_scene_unit=False)
 o=b.context.object;o.name=p.stem;o.data.materials.append(mat)
names=['01 Wheel L','02 Wheel R','03 Beam and clamps','04 Rocker tub','05 Battery and power','06 Logic shelf','07 Lid and nose','08 Neck','09 Head','10 Phone','11 Face','12 Rear cover']
groups=[];objs={}
for n in names:
 c=b.data.collections.new(n);s.collection.children.link(c);e=b.data.objects.new(n,None);c.objects.link(e);groups.append(e)
def group(n):
 if n.startswith(('L ','R ')):
  if n[2:].startswith(('13_','6804','keeper','case','ST','bus','servo')):return 4
  return 1 if n[0]=='L' else 2
 if 'clamp' in n or n=='A8 Tie':return 3
 if n.startswith('A8 Guard'):return 1 if '-' in n else 2
 if n in ['A8 Tub','A8 Retainer'] or 'Shelf bracket' in n:return 4
 if n=='A8 Lid':return 7
 if n.startswith('A8 '):return 5 if n[3:] in ['Power bay','Pack','Cradle','Drive BEC','Bus adapter'] else 6
 if n.startswith(('27','28','6805','Tongue','shim','29','SG92')):return 8
 if n.startswith(('S23','camera','Camera','Eye','Glint')):return 10
 if n.startswith(('20','21')):return 11
 if n.startswith(('23','BackScrew')):return 12
 return 9
with open('Parts.csv','w') as f:
 w=csv.writer(f);w.writerow(['Tray','Blender part','Revision'])
 for o in list(s.objects):
  if o.type!='MESH' or o.name=='Plane':continue
  n=o.name;i=group(n);objs[o]=i
  for c in list(o.users_collection):c.objects.unlink(o)
  e=groups[i-1];e.users_collection[0].objects.link(o);o.parent=e
  w.writerow([names[i-1],n,'V8.2 interface' if (D/'revised'/(n+'.stl')).exists() else 'carried over'])
for c in list(b.data.collections):
 if not c.objects and not c.children:b.data.collections.remove(c)
s.frame_end=121;s.render.resolution_x=1160;s.render.resolution_y=940;s.render.resolution_percentage=100;s.cycles.samples=5
def aim(pos,focus,scale):
 cam.location=pos;cam.rotation_euler=(Vector(focus)-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=scale
def pose(f,label,offsets,focus,size):
 s.timeline_markers.new(label,frame=f)
 for i,e in enumerate(groups,1):e.location=offsets.get(i,(0,0,0));e.keyframe_insert(data_path='location',frame=f)
 aim(Vector(focus)+Vector((-600,370,235)),focus,size)
 for p in ('location','rotation_euler'):cam.keyframe_insert(data_path=p,frame=f)
 cam.data.keyframe_insert(data_path='ortho_scale',frame=f)
pose(1,'Assembled',{},(15,0,63),318)
off={1:(0,-130,0),2:(0,130,0),3:(-88,0,0),5:(0,0,57),6:(0,0,98),7:(0,0,136),8:(0,0,177),**{i:(0,0,221) for i in range(9,13)}}
pose(61,'Modules',off,(12,0,146),642)
pose(121,'Head service',{**off,10:(-90,0,221),11:(-166,0,221),12:(140,0,221)},(0,0,179),728)
s.frame_set(1)
b.data.texts.new('START HERE').write('V8.2 | Assembly study in mm. Camera view. Jump to 1 complete, 61 modules, 121 phone. Select numbered empties to isolate groups. Explosions illustrate grouping only. Read Start.html before fabrication. No powered testing.')
b.ops.object.select_all(action='DESELECT');b.context.view_layer.objects.active=groups[2]
b.ops.wm.save_as_mainfile(filepath=str(D/'Marc-V8.2.blend'))
def render(n):
 s.render.filepath=str(D/(n+'.png'));b.ops.render.render(write_still=True)
for f,n in [(1,'Marc'),(61,'Modules'),(121,'Service')]:s.frame_set(f);render(n)
cam.animation_data_clear();cam.data.animation_data_clear()
def detail(n,idx,offset,v,focus,size):
 s.frame_set(1)
 for o,i in objs.items():o.hide_render=i not in idx
 for i,e in enumerate(groups,1):e.animation_data_clear();e.location=offset.get(i,(0,0,0))
 aim(v,focus,size);render(n)
detail('Frame',[1,2,3,4],{1:(0,-62,0),2:(0,62,0),3:(0,0,64)},(-290,198,348),(20,0,23),419)
detail('Stack',[4,5,6,7],{5:(0,0,48),6:(0,0,83),7:(0,0,119)},(270,385,308),(20,0,65),300)
detail('Face',[8,9,10,11,12],{8:(0,0,0),9:(0,0,57),10:(-69,0,57),11:(-136,0,57),12:(118,0,57)},(-390,487,299),(0,0,122),431)
detail('Joint',[2,3],{3:(0,0,35)},(-214,-134,149),(-32,62,12),116)
