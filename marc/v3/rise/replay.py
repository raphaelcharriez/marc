from pathlib import Path
import sys
R=Path(__file__).resolve().parent
sys.path.insert(0,str(R.parent))
src=(R.parent.parent/'v2/build.py').read_text().replace("str(root.parent/\"v2\")","str(R.parent.parent/'v2')").replace("str(root)","str(R.parent.parent/'v2')")
src=src.replace('k*68,0,0),17,27','k*66,21,0),12,10').replace('k*84,0,0','k*84,21,0').replace('[-46,65]','[-28,65]').replace('9.5+55.5','18.5+46.5')
v3=(R.parent/'build.py').read_text()
v3=v3[v3.index('exec(src'):v3.index('with open(root/\'sweep')]
v3=v3.replace('(55,37,15','(65,37,15').replace('(51,60,21','(62,62,21').replace('(41,67,24','(55,67,24').replace('(32,68,24','(45,68,24')
v3=v3.replace('x,y,z=p','x,y,z=p\n if c=="lift":y+=21\n if j in ["L","R"]:y+=18').replace('(k*64,0,0)','(k*64,21,0)').replace('k*54,-40,-16),(50,36,54)','k*54,-5,-13),(50,28,54)')
v3=v3.replace("b.context.view_layer.update()", "head.location.y=-29\nb.context.view_layer.update()")
exec(v3)
import numpy as np
motion=np.loadtxt(R/'motion.csv',delimiter=',',skiprows=1)
fixed=[o for o in hardware if o.parent==base]+[housing]+[o for o in base.children if o.name.startswith('Shoulder')]
fixedtrees=[(o.name,tree(verts(o))) for o in fixed]
moving=[(o.name,verts(o)) for o in hardware if o.parent in bars]
tub=np.array([tuple(v) for v in verts(housing)[0]])
with open(R/'clearance.csv','w') as f:
 w=csv.writer(f);w.writerow(['bar_deg','yaw_deg','rear_head','motor_interference'])
 for a in range(-7,33):
  T=rot(Vector((0,21,34)),'X',a)
  clashes=[n+' / '+k for n,pair in moving for k,tr in fixedtrees if tr.overlap(tree(pair,T))]
  ts=[tree(tire(x),T@Matrix.Translation((0,21,0))) for x in (-84,84)]
  for yaw in range(0,26):
   H=tree(skin,rot(Vector((0,-29,116)),'Z',yaw))
   w.writerow([a,yaw,int(any(H.overlap(t) for t in ts)),', '.join(clashes)])
minz=min(np.min(1000*r[20]+(tub[:,2]-34)*cos(r[2])+tub[:,1]*sin(r[2])) for r in motion)
print('Minimum nominal tub height',minz,flush=True)
(R/'height.txt').write_text(str(minz))
base.rotation_mode='QUATERNION'
s.render.fps=25;s.frame_start=1;s.frame_end=98
for i,r in enumerate(motion[::10]):
 f=i+1
 x,y,z,w,qx,qy,qz,left,wl,rl,right,wr,rr=r[18:]
 base.location=(1000*y,-1000*x,1000*z)
 base.rotation_quaternion=(w,qy,-qx,qz)
 base.keyframe_insert(data_path='location',frame=f);base.keyframe_insert(data_path='rotation_quaternion',frame=f)
 for arm,a in zip(bars,[left,right]):
  arm.rotation_euler.x=a;arm.keyframe_insert(data_path='rotation_euler',frame=f)
# Simulation +X forward to Blender -Y. Positive Y in MuJoCo maps to +X in Blender.
for f,n in [(1,'Prepare'),(14,'Rise'),(39,'Hold'),(64,'Lower'),(82,'Settle')]:s.timeline_markers.new(n,frame=f)
cam.location=(-525,-329,193);cam.data.clip_start=40;aim(cam,(0,29,94))
s.render.resolution_x=864;s.render.resolution_y=760;s.cycles.samples=5
s.frame_set(1);b.context.preferences.filepaths.save_version=0
for area in b.context.screen.areas:
 if area.type=='VIEW_3D':
  sp=area.spaces.active;sp.overlay.show_overlays=False;sp.region_3d.view_perspective='CAMERA';sp.shading.color_type='MATERIAL'
b.ops.wm.save_as_mainfile(filepath=str(R/'Marc-rise.blend'))
if '--check' in sys.argv:sys.exit(0)
for f in [1,50]:
 s.frame_set(f);s.render.filepath=str(R/('Up.png' if f==50 else 'Rest.png'));b.ops.render.render(write_still=True)
