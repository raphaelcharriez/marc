import bpy as b, math, json, csv
from mathutils import Matrix as M,Vector
from pathlib import Path
root=Path(__file__).parent
s=b.context.scene;s.frame_set(1)
head=json.loads((root.parent/'v3/head/scene.json').read_text())
def spin(x,z,a,axis):
 p=Vector((x,0,z));return M.Translation(p)@M.Rotation(math.radians(a),4,axis)@M.Translation(-p)
s.timeline_markers.clear()
s.camera.data.animation_data_clear()
objs={}
for o in list(s.objects):
 o.animation_data_clear()
 if o.hide_render or o.type=='CURVE':b.data.objects.remove(o,do_unlink=True);continue
 if o.type!='MESH' or o.name=='Plane':continue
 n=o.name
 if n.endswith(('_R','_L')) and not n.startswith(('ST3215','servo_tail','10_','12_','13_','6804')):continue
 objs[o]=o.matrix_world.copy()
s.frame_end=48;s.render.fps=24
rows=list(csv.reader(open(root/'preview.csv')))[1:]
for i in range(48):
 t,a,y,e,p,dx,_=map(float,rows[round(i*500/24)])
 for o,m in objs.items():
  n=o.name
  mat=spin(28,0,-a,'Y')
  if (n in head and head[n][1]>=-4) or n.startswith(('Eye','Glint','Camera')):
   mat=mat@spin(-22,0,y,'Z')
  if n.startswith(('Eye','Glint')):mat=mat@M.Translation((0,0,92))@M.Diagonal((1,1,e,1))@M.Translation((0,0,-92))
  o.matrix_world=mat@m
  for k in ['location','rotation_euler','scale']:o.keyframe_insert(data_path=k,frame=i+1)
 for m in b.data.materials:
  if m.name=='Opal':
   m.diffuse_color=(1,.65-.36*p,.25-.18*p,1);m.keyframe_insert(data_path='diffuse_color',frame=i+1)
for i,n in [(1,'Notice'),(9,'Inhale'),(17,'Giggle'),(38,'Settle')]:s.timeline_markers.new(n,frame=i)
s.frame_set(1);s.render.resolution_x=720;s.render.resolution_y=640
s.render.engine='BLENDER_WORKBENCH'
sh=s.display.shading;sh.light='STUDIO';sh.color_type='MATERIAL';sh.show_cavity=True;sh.cavity_type='WORLD'
s.display.render_aa='8';s.view_settings.view_transform='Standard'
s.render.filepath=str(root/'frames')+'/'
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=str(root/'Giggle.blend'))
b.ops.render.render(animation=True)
