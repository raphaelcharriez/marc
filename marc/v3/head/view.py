import bpy as b,json
from pathlib import Path
root=Path(__file__).parent
src=(root.parent/'module'/'view.py').read_text()
exec(src[:src.index('meta=json')])
colors.update(blue=material('Power',(.05,.25,.4)),ink=material('OLED',(.002,.003,.004),.28),warm=material('Opal',(1,.62,.28)),light=material('LED',(1,.34,.016)),white=material('Highlight',(1,.92,.55)))
for col,power in [('warm',.8),('light',3.5),('white',5)]:
 node=colors[col].node_tree.nodes.get('Principled BSDF')
 node.inputs['Emission Color'].default_value=colors[col].diffuse_color
 node.inputs['Emission Strength'].default_value=power
parts={};meta={}
for folder in [root.parent/'chassis',root]:
 for n,(col,j,*_) in json.loads((folder/'scene.json').read_text()).items():
  b.ops.wm.stl_import(filepath=str(folder/'scene'/(n+'.stl')),use_scene_unit=False)
  o=b.context.object;o.name=n;parts[n]=o;meta[n]=j if folder==root else -9
  o.data.materials.append(colors[col])
  e=o.modifiers.new('Edge highlights','BEVEL');e.width=.24;e.segments=3;e.harden_normals=True
  o.modifiers.new('Normals','WEIGHTED_NORMAL')
def spot(n,p,d,c):
 b.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=32)
 o=b.context.object;o.name=n;o.scale=d;o.data.materials.append(colors[c]);o.location=p;parts[n]=o;meta[n]=-2
 for face in o.data.polygons:face.use_smooth=True
for k in [-1,1]:
 b.ops.mesh.primitive_cube_add(size=1)
 o=b.context.object;o.name='Eye '+str(k);parts[o.name]=o;meta[o.name]=-2;o.dimensions=(16,16,30)
 b.ops.object.transform_apply(location=False,rotation=False,scale=True)
 e=o.modifiers.new('Round','BEVEL');e.width=7.97;e.segments=16
 o.data.materials.append(colors['light']);o.location=(-57.45,k*15,92);o.scale.x=.045
 spot('Glint'+str(k),(-57.95,k*15+2,99),(.15,2,3),'white')
spot('Camera',(-57.35,68,92),(.22,1.95,1.95),'slate' if 'slate' in colors else 'dark')
original={n:o.location.copy() for n,o in parts.items()}
exec(src[src.index('def aim'):src.index('for f,(title')].replace('size=10000,location=(0,0,-34)','size=10000,location=(0,0,-34)'))
s.render.resolution_x=1220;s.render.resolution_y=1030;s.cycles.samples=8
for f,(title,centre,camdir,width) in enumerate([('Marc',(-7,0,62),(-580,-345,167),345),('Service',(-15,0,83),(-250,-570,251),455),('Rear',(-7,0,60),(470,-372,243),343),('Neck',(-16,0,60),(-370,-430,280),342)],1):
 for n,o in parts.items():
  j=meta[n];o.location=original[n];hide=False
  if f==2:
   if j>=-3:o.location.z+=25
   o.location.x+= {-3:-94,-2:-56,-1:-20,2:33,3:81}.get(j,0)
   if n.startswith('Ear'):o.location.z+=25
   if n.startswith('Shoe') or n.startswith('RGB'):o.location.z-=23
  if f==4:
   hide=j in [-3,-2,-1,1,2,3] or n.startswith('22_frame')
   if j==-4:o.location.z+=32
   if n in ['28_stop','Tongue']:o.location.z+=12
   if j==0:o.location.z+=62
  o.hide_render=o.hide_viewport=hide
  for key in ['location','hide_render','hide_viewport']:o.keyframe_insert(data_path=key,frame=f)
 cam.location=Vector(centre)+Vector(camdir);aim(cam,centre);cam.data.ortho_scale=width
 for prop in ['location','rotation_euler']:cam.keyframe_insert(data_path=prop,frame=f)
 cam.data.keyframe_insert(data_path='ortho_scale',frame=f)
 s.timeline_markers.new(title,frame=f)
s.frame_end=4;s.frame_set(1);b.context.preferences.filepaths.save_version=0
exec(src[src.index('for area in b.context.screen'):].replace('Wheel-module','Marc-3.4'))
