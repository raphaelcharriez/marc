import bpy as b,sys
from pathlib import Path
from math import *
from mathutils import Vector
root=Path(__file__).parent.resolve()
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
s.unit_settings.system='METRIC';s.unit_settings.scale_length=.001;s.unit_settings.length_unit='MILLIMETERS'
def mat(name,c,r=.43,light=0):
 m=b.data.materials.new(name);m.diffuse_color=(*c,1);m.use_nodes=True
 bs=m.node_tree.nodes.get('Principled BSDF')
 for k,v in [('Base Color',(*c,1)),('Roughness',r),('Emission Color',(*c,1)),('Emission Strength',light)]:bs.inputs[k].default_value=v
 return m
iv=mat('Chalk',(.84,.805,.708));sage=mat('Lichen',(.246,.373,.303));mist=mat('Celadon',(.5,.606,.515));rub=mat('Carbon',(.025,.028,.027),.66);slate=mat('Slate',(.069,.079,.073));ink=mat('Smoked glass',(.006,.009,.011),.24);eye=mat('Phosphor',(.99,.974,.877),.26,2.6);dot=mat('Vermilion',(.94,.128,.013),.36);gap=mat('Shadow',(.13,.145,.129));rim=mat('Satin aluminium',(.48,.49,.46));bg=mat('Stone',(.54,.555,.53))
collection=s.collection;parent=None
def finish(o,p,m):
 o.location=p;o.parent=parent
 if m:
  o.data.materials.append(m)
  for f in o.data.polygons:f.use_smooth=True
 return o
def group(n,p):
 o=b.data.objects.new(n,None);collection.objects.link(o);o.empty_display_size=4;return finish(o,p,None)
def geo(n,V,F,m,p=(0,0,0),sub=0):
 me=b.data.meshes.new(n);me.from_pydata(V,[],F);me.update()
 o=b.data.objects.new(n,me);collection.objects.link(o)
 if sub:
  a=o.modifiers.new('Surface','SUBSURF');a.levels=sub;a.render_levels=sub
 return finish(o,p,m)
def loft(n,loops,m,p=(0,0,0),sub=1):
 N=len(loops[0]);K=len(loops);V=sum(loops,[]);F=[]
 for j in range(K-1):
  for i in range(N):
   a=j*N+i;c=j*N+(i+1)%N;F.append((a,c,c+N,a+N))
 F.extend([tuple(reversed(range(N))),tuple(range((K-1)*N,K*N))])
 return geo(n,V,F,m,p,sub)
def angles(n=64):return [i*tau/n for i in range(n)]
def power(v,e):return copysign(abs(v)**e,v)
def oval(n,p,d,m):
 b.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=32)
 o=b.context.object;o.name=n;o.scale=d;collection.objects.link(o);s.collection.objects.unlink(o)
 return finish(o,p,m)
def disc(n,p,r,w,m):
 path=[(-w/2,r*.8),(-w/2,r*.96),(-w*.44,r),(w*.44,r),(w/2,r*.96),(w/2,r*.8)]
 return loft(n,[[(x,t*cos(a),t*sin(a)) for a in angles()] for x,t in path],m,p)
def panel(n,profile,m,p=(0,0,0)):
 # Cross sections perpendicular to the viewing axis, back to front.
 return loft(n,[[(w*power(cos(a),e),y,h*power(sin(a),e)) for a in angles(96)] for y,w,h,e in profile],m,p,2)
def band(n,profile,m):
 return loft(n,[[(x*cos(a),y*sin(a),z) for a in angles()] for z,x,y in profile],m)
def button(n,x,y,z,r,m):return disc(n,(x,y,z),r,2,m)
collection=b.data.collections.new('MARC  /  02');s.collection.children.link(collection)
glow=mat('Honey',(1,.36,.025),.28,3)
warm=mat('Lantern',(1,.62,.23),.45,1.1)
paper=mat('Sand',(.54,.475,.43))
base=parent=group('Chassis',(0,0,34))
housing=panel('Battery housing',[(54,30,12,.6),(51,53,20,.54),(36,62,23,.54),(-33,62,23,.54),(-45,54,20,.54),(-48,32,12,.54)],iv)
collar=band('Collar',[(15,36,31),(22,34,29),(26,25,23),(34,22,20),(35,21,19)],iv)
collar.location.y=-12
yawring=band('Yaw joint',[(33,20,18),(37,20,18),(39,19,17)],slate)
yawring.location.y=-12
head=parent=group('Head yaw',(0,-14,82))
shell=panel('Porcelain shell',[(39,56,28,.58),(38,74,38,.51),(29,86,46,.49),(9,88,47,.49),(-24,88,47,.49),(-35,85,44,.49),(-37,79,40,.46),(-37,67,32,.45)],iv)
sys.path.insert(0,str(root))
from cradle import mesh
V,F=mesh()
framepart=geo('S23 | open fit tray',[(x,-24.4-z,y) for x,y,z in V],F,sage)
# Local phone coordinates before moving carrier back 1 mm.
phone=parent=group('S23 | removable',(0,1,0))
panel('S23 | 146.3 x 70.9 x 7.6',[(-27.8,70,32,.26),(-27.8,73.15,35.45,.26),(-28,73.15,35.45,.26),(-35.2,73.15,35.45,.26),(-35.4,73,35.3,.26)],rim)
for z in (-16,0,16):
 oval('Rear lens allowance',(-61,-27.8,z),(7,3.5,7),ink)
panel('Black lens',[(-36,74,36,.42),(-37.7,74,36,.42),(-38,72,34,.42),(-38.1,66,31,.42)],ink)
oval('Selfie lens',(-68,-38.2,0),(2,.4,2),slate)
ink.node_tree.nodes.get('Principled BSDF').inputs['Specular IOR Level'].default_value=.14
bars=[]
for k in [-1,1]:
 parent=phone
 panel('Pixel eyes',[(-38,8,15,.79),(-38.6,8,15,.79),(-39,7,14,.79)],glow,(k*15,0,0))
 oval('Catchlight',(k*15-2,-39.1,8),(2.1,.3,3),eye)
 parent=head
 loft('Ear light',[[(k*(54+dx)+r*cos(a),-1+r*.84*sin(a),z) for a in angles()] for z,r,dx in [(39,18,0),(46,16,0),(62,10,3),(70,5,5),(71,2,5)]],warm)
 parent=base
 disc('Shoulder',(k*68,0,0),17,27,mist)
 arm=parent=group('Lift L' if k<0 else 'Lift R',(k*84,0,0));bars.append(arm)
 for y in [-46,65]:
  disc('Driven front' if y<0 else 'Free rear',(0,y,0),34,19,rub)
  for side in [-1,1]:
   disc('Hub',(side*9,y,0),27,3,iv)
   disc('Hub seam',(side*10.5,y,0),19,1,gap)
   disc('Cap',(side*11,y,0),18.4,1.6,iv)
 # capsule across both axles
 loft('Lift shell',[[(k*19+x,9.5+55.5*(1 if cos(a)>=0 else -1)+r*cos(a),r*sin(a)) for a in angles(96)] for x,r in [(-6,14),(-6,18),(-4,20),(4,20),(6,18),(6,14)]],iv)
def part(name,p,d,m):
 b.ops.mesh.primitive_cube_add(size=1)
 o=b.context.object;o.name=name;o.dimensions=d;b.ops.object.transform_apply(location=False,rotation=False,scale=True)
 mod=o.modifiers.new('Soft corners','BEVEL');mod.width=min(1.6,min(d)*.24);mod.segments=4
 o.modifiers.new('Normals','WEIGHTED_NORMAL')
 return finish(o,p,m)
parent=head
pcb=mat('PCB',(.026,.21,.19));brass=mat('Copper',(.7,.32,.08))
part('C3 reserve',(0,11,6),(31,19,4),pcb)
part('Radio shield',(0,11,10),(15,14,4),rim)
for k in [-1,1]:
 part('LED plate',(54*k,0,35),(23,13,2),pcb)
 for dx in [-5,5]:part('RGB',(54*k+dx,0,38),(5,5,3),warm)
parent=base
part('Battery reserve',(0,18,-5),(70,36,18),slate)
part('Logic reserve',(0,19,10),(52,24,3),pcb)
part('S3 shield',(8,19,14),(19,16,5),rim)
part('Yaw reserve',(0,-14,6),(24,13,24),sage)
part('IMU reserve',(0,-33,-5),(22,14,4),pcb)
for k in [-1,1]:
 part('Lift actuator reserve',(k*48,3,0),(20,32,30),slate)
 part('Motor reserve',(k*34,-32,0),(34,14,15),brass)
parent=None;collection=s.collection
geo('Studio',[(-6000,-6000,0),(6000,-6000,0),(6000,6000,0),(-6000,6000,0)],[(0,1,2,3)],paper)
back=mat('Cove',(.5,.42,.36),.9,.85)
rings=[(485,-2),(525,0),(607,16),(670,61),(713,129),(725,200),(725,1500)]
verts=[(r*cos(a),r*sin(a),z) for r,z in rings for a in angles(128)]
geo('Seamless cove',verts,[(j*128+i,(j+1)*128+i,(j+1)*128+(i+1)%128,j*128+(i+1)%128) for j in range(len(rings)-1) for i in range(128)],back,sub=2)
def aim(o,p):o.rotation_euler=(Vector(p)-o.location).to_track_quat('-Z','Y').to_euler()
for loc,w,size in [((-390,-540,720),13500000,1000),((510,-270,540),4600000,850),((80,540,770),11000000,800)]:
 b.ops.object.light_add(type='AREA',location=loc);o=b.context.object;o.data.energy=w;o.data.shape='DISK';o.data.size=size;aim(o,(0,0,35))
s.world=b.data.worlds.new('Daylight');s.world.color=(.55,.57,.6)
b.ops.object.camera_add();cam=s.camera=b.context.object;cam.data.type='ORTHO';cam.data.clip_end=30000
s.render.engine='CYCLES';s.cycles.samples=10;s.cycles.use_denoising=True;s.render.resolution_percentage=100
s.render.resolution_x=1200;s.render.resolution_y=1100
s.cycles.samples=8
s.view_settings.view_transform='AgX'
cam.data.type='PERSP';cam.data.lens=73;cam.data.clip_start=325
from mathutils.bvhtree import BVHTree
b.context.view_layer.update()
dg=b.context.evaluated_depsgraph_get()
def tree(o):
 ev=o.evaluated_get(dg)
 return BVHTree.FromPolygons([ev.matrix_world@v.co for v in ev.data.vertices],[p.vertices[:] for p in ev.data.polygons])
with open(root/'fit.txt','w') as f:
 for ob in [framepart, next(o for o in phone.children if o.name.startswith('S23'))]:
  f.write(ob.name+' shell triangle crossings '+str(len(tree(shell).overlap(tree(ob))))+'\n')
  skin=tree(shell)
  ev=ob.evaluated_get(dg)
  f.write('Nearest vertex to exterior %.2f mm\n'%min(skin.find_nearest(ev.matrix_world@v.co)[3] for v in ev.data.vertices))
if "--check"  in sys.argv:sys.exit(0)
for i,(name,az,el,d,z,py,fy,sy) in enumerate([('Marc-V2',-38,14,629,91,0,0,0),('Layers',-57,21,895,151,-106,-20,90),('Inside',-32,26,650,92,0,0,0)]):
 head.rotation_euler.z=radians(9 if i==0 else 0)
 phone.location.y=py+1;framepart.location.y=fy;shell.location.y=sy
 head.location.z=82 if i!=1 else 151
 for ob in [shell,housing,phone,*phone.children,*[o for o in head.children if o.name.startswith('Ear light')]]:
  ob.hide_render=i==2 and ob!=phone
  ob.hide_viewport=ob.hide_render
  for prop in ['hide_render','hide_viewport']:ob.keyframe_insert(data_path=prop,frame=i+1)
  if ob.name.startswith('Ear light'):ob.location.y=sy
 t=radians(az);h=radians(el)
 cam.location=(d*sin(t)*cos(h),-d*cos(t)*cos(h),z+d*sin(h));aim(cam,(0,0,z))
 cam.data.clip_start=480 if i==1 else 325;cam.data.keyframe_insert(data_path='clip_start',frame=i+1)
 for o in [head,phone,framepart,shell,cam,*[o for o in head.children if o.name.startswith('Ear light')]]:
  for prop in ['location','rotation_euler']:o.keyframe_insert(data_path=prop,frame=i+1)
 s.timeline_markers.new(name,frame=i+1)
s.frame_end=3
for area in b.context.screen.areas:
 if area.type=='VIEW_3D':
  sp=area.spaces.active;sp.overlay.show_overlays=False;sp.region_3d.view_perspective='CAMERA';sp.shading.color_type='MATERIAL'
s.frame_set(1);b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=str(root/'Marc-V2.blend'))
for marker in s.timeline_markers:
 s.frame_set(marker.frame);s.render.filepath=str(root/(marker.name+'.png'));b.ops.render.render(write_still=True)
