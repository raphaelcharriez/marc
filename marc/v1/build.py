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
collection=b.data.collections.new('MARC  /  01');s.collection.children.link(collection)
glow=mat('Honey',(1,.36,.025),.28,3)
warm=mat('Lantern',(1,.62,.23),.45,1.1)
paper=mat('Sand',(.54,.475,.43))
base=parent=group('Chassis',(0,0,34))
panel('Battery housing',[(54,30,12,.6),(51,53,20,.54),(36,62,23,.54),(-33,62,23,.54),(-45,54,20,.54),(-48,32,12,.54)],iv)
collar=band('Collar',[(15,36,31),(22,34,29),(26,25,23),(34,22,20),(35,21,19)],iv)
collar.location.y=-12
yawring=band('Yaw joint',[(33,20,18),(37,20,18),(39,19,17)],slate)
yawring.location.y=-12
head=parent=group('Head yaw',(0,-14,82))
panel('Porcelain shell',[(39,56,28,.58),(38,74,38,.51),(29,86,46,.49),(9,88,47,.49),(-24,88,47,.49),(-35,85,44,.49),(-37,79,40,.46),(-37,67,32,.45)],iv)
panel('Android | Pixel 4a • 144 x 69.4', [(-28,69,32,.38),(-29,72,34.7,.38),(-36,72,34.7,.38),(-36.2,69,32,.38)],slate)
panel('Black lens',[(-36,74,36,.42),(-37.7,74,36,.42),(-38,72,34,.42),(-38.1,66,31,.42)],ink)
oval('Selfie lens',(-64,-38.2,25),(2,.4,2),slate)
ink.node_tree.nodes.get('Principled BSDF').inputs['Specular IOR Level'].default_value=.14
bars=[]
for k in [-1,1]:
 parent=head
 panel('Pixel eyes',[(-38,8,15,.79),(-38.6,8,15,.79),(-39,7,14,.79)],glow,(k*15,0,0))
 oval('Catchlight',(k*15-2,-39.1,8),(2.1,.3,3),eye)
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
 loft('Lift shell',[[(k*17+x,9.5+55.5*(1 if cos(a)>=0 else -1)+r*cos(a),r*sin(a)) for a in angles(96)] for x,r in [(-6,14),(-6,18),(-4,20),(4,20),(6,18),(6,14)]],iv)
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
for i,(name,az,el,d,z,lift,yaw) in enumerate([('Marc',-38,14,629,91,0,9),('Curious',19,6,605,91,0,-29),('Lift',-68,9,750,106,42,0),('Profile',90,2,610,91,0,0)]):
 a=radians(lift)
 base.location.z=34+46*sin(a)
 head.rotation_euler.z=radians(yaw)
 for bar in bars:bar.rotation_euler.x=a
 t=radians(az);h=radians(el)
 cam.location=(d*sin(t)*cos(h),-d*cos(t)*cos(h),z+d*sin(h));aim(cam,(0,0,z))
 frame=i+1
 for o in [base,head,*bars,cam]:
  for prop in ['location','rotation_euler']:o.keyframe_insert(data_path=prop,frame=frame)
 s.timeline_markers.new(name,frame=frame)
s.frame_end=4
for area in b.context.screen.areas:
 if area.type=='VIEW_3D':
  sp=area.spaces.active;sp.overlay.show_overlays=False;sp.region_3d.view_perspective='CAMERA';sp.shading.color_type='MATERIAL'
s.frame_set(1);b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=str(root/'Marc-V1.blend'))
for marker in s.timeline_markers:
 s.frame_set(marker.frame);s.render.filepath=str(root/(marker.name+'.png'));b.ops.render.render(write_still=True)
