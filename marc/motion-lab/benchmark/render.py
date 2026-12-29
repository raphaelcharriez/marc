from pathlib import Path
import bpy,json,sys
folder=Path(sys.argv[sys.argv.index("--")+1] if "--" in sys.argv else "demo/stretch")
assert folder.as_posix() in ("hardware","hardware/stretch","demo","demo/stretch")
(folder/"frames").mkdir(exist_ok=True)
label=("synthetic" if folder.parts[0]=="demo" else "bench fit") + (" 3x" if folder.name=="stretch" else "")
from mathutils import Vector,Matrix
from pathlib import Path
s=bpy.context.scene
s.render.engine='BLENDER_WORKBENCH'
sh=s.display.shading
sh.light='STUDIO'
sh.color_type='MATERIAL'
sh.show_cavity=True
s.display.render_aa='8'
s.render.resolution_x=800
s.render.resolution_y=640
s.render.resolution_percentage=100
s.render.image_settings.file_format='PNG'
s.render.filepath=str((folder/'frames').resolve())+'/'
s.render.fps=25
s.frame_start=1
s.frame_end=240
cam=s.camera
cam.data.type='ORTHO'
cam.data.ortho_scale=432
for i,vec in enumerate([(-480,-330,410),(-310,-550,160),(-560,-280,100)]):
 t=Vector((10,0,55))
 cam.location=t+Vector(vec)
 cam.rotation_euler=(-Vector(vec)).to_track_quat('-Z','Y').to_euler()
 for f in [80*i+1,80*i+80]:
  for k in ['location','rotation_euler']:cam.keyframe_insert(k,frame=f)
poses=json.load(open(folder/'poses.json'))
for i,p in enumerate(poses):
 s.frame_set(i+1)
 cam.location=Vector([(-480,-330,410),(-310,-550,160),(-560,-280,100)][i//80])+Vector((10+.65*p['body'][0][3],.65*p['body'][1][3],55))
 cam.keyframe_insert('location',frame=i+1)
s.frame_set(1)
for o in list(s.objects):
 n=o.name
 if o.type!='MESH' or n=='Plane':continue
 key='body'
 if n.endswith(('_L','_R')) and not n.startswith(('10_','13_','ST3215','servo_tail','6804')):
  key=n[-1]+('front' if n.startswith(('04_','05_')) else 'rear' if n.startswith(('06_','07_')) else 'bar')
 if n.endswith(('_L','_R')) and key=='body':key=n[-1]+'slide'
 if n in ('hub-1','hub1','insert-1','insert1'):key=('L' if '-' in n else 'R')+'front'
 base=o.matrix_world.copy()
 o.rotation_mode='QUATERNION'
 for i,p in enumerate(poses):
  o.matrix_world=Matrix(p[key])@base
  for k in ['location','rotation_quaternion']:o.keyframe_insert(k,frame=i+1)
mat=bpy.data.materials.new('grid')
mat.diffuse_color=(.46,.42,.4,1)
for i in range(-6,7):
 for j in range(2):
  bpy.ops.mesh.primitive_cube_add(size=1,location=(50*i*j,50*i*(1-j),-33.92))
  o=bpy.context.object
  o.dimensions=(.55,650,.1) if j else (650,.55,.1)
  o.data.materials.append(mat)
s.frame_set(1)
s.objects['Plane'].hide_render=True
bpy.ops.mesh.primitive_plane_add(size=6000,location=(0,0,-34))
ground=bpy.data.materials.new('base')
ground.diffuse_color=(.86,.83,.8,1)
bpy.context.object.data.materials.append(ground)
ink=bpy.data.materials.new('ink')
ink.diffuse_color=(.025,.035,.05,1)
for i,title in enumerate(['01    SWIVEL   /   synthetic 3x','02    SNEAK   /   synthetic 3x','03    CHUCKLE   /   synthetic 3x']):
 bpy.ops.object.text_add()
 o=bpy.context.object
 o.parent=cam
 o.data.body=title.replace("synthetic 3x",label)
 o.data.size=10
 o.data.materials.append(ink)
 for j in range(3):
  o.location=(-195,146,-150 if j==i else 150)
  for f in [80*j+1,80*j+80]:o.keyframe_insert('location',frame=f)
s.view_settings.exposure=0.85
bpy.ops.render.render(animation=True)
