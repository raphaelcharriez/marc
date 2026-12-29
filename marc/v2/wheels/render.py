from pathlib import Path
src=Path(__file__).resolve().parents[1].joinpath('build.py').read_text()
exec(src[:src.index(' for y in [-46,65]:')].replace('sys.path.insert(0,str(root))','sys.path.insert(0,str(root.parent))')+"""
 loft('Lift shell',[[(k*19+x,9.5+55.5*(1 if cos(a)>=0 else -1)+r*cos(a),r*sin(a)) for a in angles(96)] for x,r in [(-6,14),(-6,18),(-4,20),(4,20),(6,18),(6,14)]],iv)
"""+src[src.index('def part('):src.index('from mathutils.bvhtree')])
rollers=mat('Graphite',(.048,.046,.043),.54)
for arm in bars:
 parent=arm
 loft('Drive | 5 mm central tread',[[(x,r*cos(a)-46,r*sin(a)) for a in angles(96)] for x,r in [(-9.5,27),(-9.5,32),(-9,33),(-7,33.2),(-2.8,33.2),(-2.5,34),(2.5,34),(2.8,33.2),(7,33.2),(9,33),(9.5,32),(9.5,27)]],rub)
 disc('Rear | drum',(0,65,0),24,19.6,slate)
 for side in [-1,1]:
  for y in [-46,65]:
   disc('Cheek',(side*10.4,y,0),27,1.5,iv)
   disc('Seam',(side*11.18,y,0),19,.28,gap)
   disc('Button cap',(side*11.5,y,0),18.4,.6,iv)
  for j in range(14):
   a=(j+(side+1)*.25)*tau/14
   ctr=Vector((side*4.8,65+29.6*sin(a),-29.6*cos(a)))
   def along(o):
    o.rotation_euler=(0,-a,pi/2)
   along(loft('Free roller',[[(u,r*cos(t),r*sin(t)) for t in angles(24)] for u,r in [(-5.15,2),(-5.15,3.8),(-4.8,4),(0,4.6),(4.8,4),(5.15,3.8),(5.15,2)]],rollers,ctr))
   along(disc('Roller pin',ctr,.75,13.5,rim))
   h=a+pi/14
   tab=part('Pin seat',(side*4.8,65+26.7*sin(h),-26.7*cos(h)),(6,1.9,8),slate)
   tab.rotation_euler.x=h
parent=None
s.render.resolution_x=1152;s.render.resolution_y=980
for i,name in enumerate(['Marc','Module','Rollers']):
 head.rotation_euler.z=radians(9)
 for o in list(s.objects):
  if o.type!='MESH' or o.name in ('Studio','Seamless cove'):continue
  off=i>0 and o.parent!=bars[0]
  if i==2 and (o.name.startswith('Lift shell') or (o.name.startswith(('Cheek','Seam','Button cap')) and o.location.x<0)):off=True
  o.hide_render=o.hide_viewport=off
  for prop in ['hide_render','hide_viewport']:o.keyframe_insert(data_path=prop,frame=i+1)
 target=[(0,0,91),(-92,9,34),(-85,34,34)][i]
 cam.location=Vector(target)+Vector([(-402,-496,161),(-374,-213,167),(-243,161,119)][i])
 aim(cam,target);cam.data.clip_start=10
 for prop in ['location','rotation_euler']:cam.keyframe_insert(data_path=prop,frame=i+1)
 s.timeline_markers.new(name,frame=i+1)
s.frame_end=3
s.frame_set(1);b.context.preferences.filepaths.save_version=0
for area in b.context.screen.areas:
 if area.type=='VIEW_3D':
  sp=area.spaces.active;sp.overlay.show_overlays=False;sp.region_3d.view_perspective='CAMERA';sp.shading.color_type='MATERIAL'
b.ops.wm.save_as_mainfile(filepath=str(root/'Marc-wheels.blend'))
for marker in sorted(s.timeline_markers,key=lambda m:m.frame)[1:]:
 s.frame_set(marker.frame);s.render.filepath=str(root/(marker.name+'.png'));b.ops.render.render(write_still=True)
