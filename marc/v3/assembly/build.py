from pathlib import Path
import sys
base=Path(__file__).parent
sys.path.insert(0,str(base))
from routes import routes
code=(base.parent/'head/view.py').read_text().split('s.render.resolution_x=1220')[0]
exec(code.replace("exec(src[:src.index(\x27meta=json\x27)])","exec(src[:src.index(\x27meta=json\x27)])\nroot=base.parent/\x27head\x27").replace('root=Path(__file__).parent',"root=base.parent/'head'"))
root=base
for n in ['14_deck','pack','27_collar']:
 b.data.objects.remove(parts.pop(n),do_unlink=True)
parts['S3'].location.z+=1.5
spec=eval((base.parent/'integration/fit.py').read_text().split('spec=')[1].split('\n')[0])
for n,(x,y,z,l,w,h) in spec.items():
 b.ops.mesh.primitive_cube_add(size=1,location=(x,y,z))
 o=b.context.object;o.name=n;o.dimensions=(l,w,h);b.ops.object.transform_apply(location=False,rotation=False,scale=True)
 parts[n]=o;meta[n]=-9
 o.data.materials.append(material(n,dict(Cell=(.04,.27,.44),UBEC=(.93,.39,.04),UART=(.29,.18,.47),Protection=(.025,.33,.28),Fuses=(.57,.12,.055))[n]))
 e=o.modifiers.new('Radius','BEVEL');e.width=1;e.segments=4
for n,p in [('14_deck','Deck36'),('27_collar','Collar37')]:
 b.ops.wm.stl_import(filepath=str(base/(p+'.stl')),use_scene_unit=False)
 o=b.context.object;parts[n]=o;o.name=n;o.data.materials.append(colors['ivory'])
 if n=='14_deck':o.rotation_euler.x=pi;o.location.z=24.4
 else:o.location=(-22,0,28.45)
palette={k:material(k,v) for k,v in dict(power=(.8,.06,.02),bus=(.95,.51,.03),pixel=(.38,.1,.75),signal=(.02,.49,.72)).items()}
for n,(c,pts) in routes.items():
 d=b.data.curves.new(n,'CURVE');d.dimensions='3D';d.bevel_depth=.7;d.bevel_resolution=3
 line=d.splines.new('POLY');line.points.add(len(pts)-1)
 for pt,v in zip(line.points,pts):pt.co=(*v,1)
 o=b.data.objects.new(n,d);s.collection.objects.link(o);parts[n]=o;meta[n]=-10;d.materials.append(palette[c])
original={n:o.location.copy() for n,o in parts.items()}
groups={}
for n,o in parts.items():
 j=meta[n];g='Harness' if j==-10 else 'Covers' if n in ['14_deck','23_back','26_cowl','17_cassette','20_bezel'] else 'Electronics' if n in spec or n in ['DRV','IMU','S3','C3'] else 'Head and neck' if j!=-9 else 'Chassis and wheels'
 if g not in groups:
  groups[g]=b.data.collections.new(g);s.collection.children.link(groups[g])
 for a in list(o.users_collection):a.objects.unlink(o)
 groups[g].objects.link(o)
s.render.resolution_x=1250;s.render.resolution_y=1100;s.cycles.samples=5
for f,(title,target,angle,width) in enumerate([('Marc',(-3,0,60),(-570,-360,162),352),('Exploded',(-5,0,116),(-300,-610,249),498),('Body',(8,0,3),(129,-167,560),235),('Head',(-7,0,99),(600,-220,160),265),('Stack',(2,0,15),(-240,-465,290),308)],1):
 for n,o in parts.items():
  j=meta[n];o.location=original[n];hide=False
  headwire=n.startswith(('Pad ','Ear ','J15'))
  if f==2:
   hide=j==-10
   if j!=-9:
    o.location.z+= { -5:29,-4:52}.get(j,82)
    o.location.x+= {-3:-87,-2:-52,-1:-20,2:44,3:99}.get(j,0)
    if n.startswith('Ear'):o.location.z+=20
   elif n.endswith(('_R','_L')):o.location.y+=48 if n.endswith('_R') else -48
   elif n=='14_deck':o.location.z+=13
  if f==3:hide=(j not in [-9,-10] or headwire or n=='14_deck')
  if f==4:hide=j in [-9,-5,-4,3] or (j==-10 and not headwire)
  if f==5:
   hide=j!=-9 or n.endswith(('_L','_R'))
   o.location.z+=dict(S3=42,DRV=42,IMU=42,UBEC=24,UART=15,Protection=12,Fuses=12).get(n,60 if n=='14_deck' else 0)
  o.hide_render=o.hide_viewport=hide
  for prop in ['location','hide_render','hide_viewport']:o.keyframe_insert(data_path=prop,frame=f)
 cam.location=Vector(target)+Vector(angle);aim(cam,target);cam.data.ortho_scale=width
 for prop in ['location','rotation_euler']:cam.keyframe_insert(data_path=prop,frame=f)
 cam.data.keyframe_insert(data_path='ortho_scale',frame=f);s.timeline_markers.new(title,frame=f)
s.frame_end=5;s.frame_set(1);b.context.preferences.filepaths.save_version=0
exec(src[src.index('for area in b.context.screen'):].replace('Wheel-module','Marc-3.7'))
