import bpy as b
from mathutils import Vector
from pathlib import Path
s=b.context.scene;c=s.camera;s.frame_set(1)
s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA';s.cycles.samples=3;s.cycles.use_denoising=True
objs=[o for o in s.objects if o.type in ('MESH','CURVE')]
def view(name,obs,d=(-.7,1,.6),w=510,h=330):
 s.render.resolution_x=w;s.render.resolution_y=h
 b.context.view_layer.update()
 pts=[o.matrix_world@Vector(p) for o in obs for p in o.bound_box]
 q=Vector(d).to_track_quat('Z','Y');c.rotation_euler=q.to_euler()
 bounds=[(min(v),max(v)) for v in zip(*[q.inverted()@p for p in pts])]
 c.location=q@Vector([sum(x)/2 for x in bounds])+Vector(d).normalized()*350
 c.data.ortho_scale=1.04*max((a[1]-a[0])*k for k,a in zip((1,w/h),bounds))
 s.render.filepath=str(Path('art',name+'.png').resolve());b.ops.render.render(write_still=True)
for o in objs:o.hide_render=True
for p in []:
 b.ops.wm.stl_import(filepath=str(p.resolve()),use_scene_unit=False);o=b.context.object
 o.data.materials.append(b.data.objects['tire' if 'TPU' in p.name else 'inner'].active_material)
 view(p.stem,[o],(-.55,-1,.95))
 o.hide_render=True
for n,keys in [('front','front 624_0 outer'),('drive','inner bridge motor gearbox encoder hub shaft insert'),('pivot','ST3215 10_carrier 13_keeper 6804 11_boss 12_backer horn'),('wheel','hub disc core tire'),('axle','rear 624_93 lock93 bolt93 collar93'),('slide','top bottom guide spring stop lower 10_carrier bolt5 nut5 spacer5')]:
 a=[]
 for o in objs:
  k=o.name
  if not k.startswith(tuple(keys.split())) or 'screw' in k or 'bolt' in k and n in ('drive','wheel'):continue
  o.hide_render=False;a.append(o)
  o.animation_data_clear()
  if n in ('pivot','wheel','axle'):o.location.y+=next((v for t,v in {'ST3215':-44,'horn':-31,'12_backer':-20,'6804':13,'13_keeper':25,'11_boss':40,'hub':-39,'disc':-20,'tire':30,'bolt93':78,'lock93':-50,'collar':-40,'rear_tube':0,'rear_in':-26,'rear_out':26,'624_93_0':-16,'624_93_14':16}.items() if k.startswith(t)),0)
  if k=='rear_tube':o.location.z=-16
  if k=='rear_mid':o.location.z=16
  if n=='slide' and k=='top':o.location.z=15
  if n=='front':
   o.location.y+=dict(front_bolt=-31,front_lock=10,front_shim=-6,front_tube=0,**{'624_0_14':-13}).get(k,0)
   if k=='front_tube':o.location.z=-13
 view('step'+n,a,(-1,.38,.24) if n!='slide' else (.2,1,.19),1000,540)
 for o in a:o.hide_render=True
