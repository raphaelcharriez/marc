from pathlib import Path
p=Path(__file__).resolve().parent.parent/'module/view.py'
src=p.read_text()
exec(src[:src.index('meta=json')])
colors['blue']=material('Power',(.065,.20,.33))
meta=json.loads((root/'scene.json').read_text());parts={}
for n,(col,j,pr,fl) in meta.items():
 b.ops.wm.stl_import(filepath=str(root/'scene'/(n+'.stl')),use_scene_unit=False)
 o=b.context.object;o.name=n;parts[n]=o;o.data.materials.append(colors[col])
 e=o.modifiers.new('Display softening','BEVEL');e.width=.33;e.segments=3;e.harden_normals=True
 o.modifiers.new('Normals','WEIGHTED_NORMAL')
exec(src[src.index('def aim'):src.index('for f,(title')].replace('size=10000,location=(0,0,-34)','size=10000,location=(0,0,-34)'))
floor=next(o for o in s.objects if o.name.startswith('Plane'))
s.render.resolution_x=1350;s.render.resolution_y=990
for f,(title,target,angle,size) in enumerate([('Frame',(36,0,0),(-350,-280,230),294),('Service',(32,0,4),(-285,-180,270),380),('Pivot',(30,-60,0),(-460,-250,220),236),('Underneath',(26,0,-6),(-280,175,-360),300)],1):
 for n,o in parts.items():
  key=n[:-2];layer=meta[n][1];side=1 if n.endswith('_R') else -1
  o.location=(0,0,0);hide=False
  if f==2:
   if layer in (1,2,3):o.location.y=side*{1:0,2:0,3:28}[layer]
   if layer in (-1,-2,4,5):o.location.z={-1:-45,-2:-62,4:37,5:75}[layer]
  if f==3:
   keys=['ST3215','horn','12_backer','10_carrier','6804','13_keeper','11_boss','01_inner']
   hide=side==1 or key not in keys
   if not hide:o.location.y=42-keys.index(key)*15
  if f==4 and n=='17_cassette':o.location.z=-42
  o.hide_render=o.hide_viewport=hide
  for prop in ['location','hide_render','hide_viewport']:o.keyframe_insert(data_path=prop,frame=f)
 for light in [l for l in s.objects if l.type=='LIGHT']:
  light.location.z=abs(light.location.z)*(-1 if f==4 else 1)
  aim(light,(46,0,0))
  for key in ['location','rotation_euler']:light.keyframe_insert(data_path=key,frame=f)
 floor.location.z=[-34,-93,-33,105][f-1];floor.keyframe_insert(data_path='location',frame=f)
 cam.location=Vector(target)+Vector(angle);aim(cam,target);cam.data.ortho_scale=size
 for prop in ['location','rotation_euler']:cam.keyframe_insert(data_path=prop,frame=f)
 cam.data.keyframe_insert(data_path='ortho_scale',frame=f)
 s.timeline_markers.new(title,frame=f)
s.frame_end=4;s.frame_set(1);b.context.preferences.filepaths.save_version=0
src=src.replace('for marker in s.timeline_markers:', 'for marker in s.timeline_markers:\n if "--under" in __import__("sys").argv and marker.frame!=4:continue')
exec(src[src.index('for area in b.context.screen'):].replace('Wheel-module','Marc-3.3'))
