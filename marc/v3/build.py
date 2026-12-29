from pathlib import Path
src=(Path(__file__).resolve().parents[1]/'v2/build.py').read_text()
exec(src[:src.index("parent=head\npcb=")].replace('sys.path.insert(0,str(root))','sys.path.insert(0,str(root.parent/"v2"))').replace('MARC  /  02','MARC  /  03'))
housing.hide_render=housing.hide_viewport=True
b.data.objects.remove(housing,do_unlink=True)
parent=base
housing=panel('V3 tub',[(55,37,15,.48),(51,60,21,.39),(41,67,24,.36),(32,68,24,.36),(-43,68,24,.36),(-55,66,22,.36),(-60,57,20,.43),(-61,42,15,.48)],iv)
collar.location.y=yawring.location.y=-27
sys.path.insert(0,str(root))
from layout import items
from study import check
import csv
from mathutils.bvhtree import BVHTree
from mathutils import Matrix
gold=mat('Brass',(.75,.37,.09),.28)
navy=mat('Carbon blue',(.035,.07,.095))
pcb=mat('Jade',(.022,.26,.19))
colors=dict(battery=mat('Ocean',(.08,.33,.48)),lift=navy,yaw=sage,drive=gold,board=pcb,shaft=rim)
hardware=[]
for n,p,d,_,c,j in items:
 parent=dict(base=base,head=head,L=bars[0],R=bars[1])[j]
 x,y,z=p
 if j in ['L','R']:x-=parent.location.x
 def add(n,p,d,m):
  ob=part(n,p,d,m);hardware.append(ob);return ob
 add(n,(x,y,z),d,colors[c])
 if c=='lift':
  k=1 if x>0 else -1
  for h in [-1,1]:add('servo flange',(x+k*12,y+23*h,z),(4,6,18),navy)
  hardware.append(disc('Spline',(k*64,0,0),5.9/2,4,rim))
 if c=='drive':
  add('motor can',(x-copysign(5,x+parent.location.x),y,z),(21,12.15,10.15),rim)
 if c=='board' and j not in ['L','R']:
  add('IC',(x,y,z+d[2]/2),(d[0]*.44,d[1]*.53,1.5),slate)
 if n.startswith('Ear'):
  for off in [-5,5]:add('Pixel',(x+off,y,z+3),(5,5,3),warm)
 if c=='battery':
  for xx in [-9,9]:add('Strap',(xx,y,z),(5,d[1]+1,d[2]+1),slate)
parent=base
for k in [-1,1]:
 cut=part('Motor sweep tool',(k*54,-40,-16),(50,36,54),slate)
 cut.modifiers.clear()
 cut.hide_render=True;cut.display_type='WIRE';cut.hide_set(True)
 mod=housing.modifiers.new('Axle pocket','BOOLEAN')
 mod.operation='DIFFERENCE';mod.object=cut;mod.solver='EXACT'
exec(src[src.index('parent=None;collection=s.collection\ngeo'):src.index('from mathutils.bvhtree')])
b.context.view_layer.update()
dg=b.context.evaluated_depsgraph_get()
def verts(o):
 ev=o.evaluated_get(dg)
 return [ev.matrix_world@v.co for v in ev.data.vertices],[p.vertices[:] for p in ev.data.polygons]
def tree(pair,mat=Matrix.Identity(4)):
 v,f=pair
 return BVHTree.FromPolygons([mat@p for p in v],f)
def rot(origin,axis,a):
 return Matrix.Translation(origin)@Matrix.Rotation(radians(a),4,axis)@Matrix.Translation(-origin)
skin=verts(shell)
# approximate tire by a conservative full 68 x 19 cylinder and both cap stacks
def tire(x):
 V=[Vector((x+w,65+r*cos(t),34+r*sin(t))) for w,r in [(-11.8,27),(-9.5,27),(-9.5,34),(9.5,34),(9.5,27),(11.8,27)] for t in angles(64)]
 F=[(k*64+j,k*64+(j+1)%64,(k+1)*64+(j+1)%64,(k+1)*64+j) for k in range(5) for j in range(64)]
 return V,F+[tuple(range(64)),tuple(range(320,384))]
with open(root/'sweep.csv','w') as f:
 wr=csv.writer(f);wr.writerow(['head_forward_mm','yaw_deg','first_rear_shell_contact_deg'])
 for offset in (0,15,25):
  for yaw in range(26):
   aTree=tree(skin,Matrix.Translation((0,-offset,0))@rot(Vector((0,-14,116)),'Z',yaw))
   wheels=[tire(x) for x in (-84,84)]
   for a in range(86):
    if any(aTree.overlap(tree(t,rot(Vector((0,0,34)),'X',a))) for t in wheels):break
   else:a='none'
   wr.writerow([offset,yaw,a])
head.location.y=-29
b.context.view_layer.update()
with open(root/'skin.csv','w') as f:
 wr=csv.writer(f);wr.writerow(['part','exterior surface crossing'])
 H=tree(verts(housing));S=tree(skin)
 for o in hardware:
  wr.writerow([o.name,bool((S if o.parent==head else H).overlap(tree(verts(o))))])
with open(root/'drive_check.csv','w') as f:
 w=csv.writer(f);w.writerow(['deg','surface_intersections_with_tub'])
 moving=[verts(o) for o in hardware if o.parent in bars]
 for a in range(36):
  T=rot(Vector((0,0,34)),'X',a)
  w.writerow([a,sum(len(H.overlap(tree(pair,T))) for pair in moving)])
if '--check' in sys.argv:sys.exit(0)
s.render.resolution_x=1100;s.render.resolution_y=940;s.cycles.samples=6
for i,(name,az,el,d,z) in enumerate([('Ground',-39,14,660,91),('Packaging',-27,26,650,95),('Chassis',-16,54,545,42),('Supported',-70,10,770,107)]):
 for o in list(s.objects):
  if o.type!='MESH' or o.name.startswith('Motor sweep') or o.name in ['Studio','Seamless cove']:continue
  hidden=(i in [1,2] and (o in [shell,housing] or o.parent==phone or o.name.startswith('Ear light'))) or (i==2 and (o.parent==head or o in [collar,yawring]))
  o.hide_render=o.hide_viewport=hidden
  for key in ('hide_render','hide_viewport'):o.keyframe_insert(data_path=key,frame=i+1)
 a=35 if i==3 else 0
 head.rotation_euler.z=radians(8 if i==0 else 0)
 base.location.z=34+46*sin(radians(a))
 for bar in bars:bar.rotation_euler.x=radians(a)
 t=radians(az);h=radians(el)
 cam.location=(d*sin(t)*cos(h),-d*cos(t)*cos(h),z+d*sin(h));aim(cam,(0,0,z))
 cam.data.clip_start=175
 for o in [base,head,*bars,cam]:
  for key in ('location','rotation_euler'):o.keyframe_insert(data_path=key,frame=i+1)
 s.timeline_markers.new(name,frame=i+1)
s.frame_end=4
exec(src[src.index('for area in b.context.screen'):].replace('Marc-V2','Marc-V3').replace('for marker in s.timeline_markers:', 'for marker in s.timeline_markers:\n if "--shell" in sys.argv and marker.frame in (2,3):continue'))
