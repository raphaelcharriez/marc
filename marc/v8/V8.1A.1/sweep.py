from parts import *
P=Path('../../motion-lab/suspension/P2/scene');v=Path('../../v7.4')
rev={p.stem:read(p) for p in Path('revised').glob('*.stl')}
for name in a:a[name]=rev.get(name,a[name])
station={'Tie':a.pop('Tie'),'Retainer':a.pop('Retainer')}
for sign in [-1,1]:station['Guard '+str(sign)]=a.pop('Guard '+str(sign))
for path in {p.name:p for p in [*P.glob('rocker*'),*P.glob('slider*'),*(v/'rocker').glob('*.stl')]}.values():
 group,n=path.stem.split('_',1)
 if n=="10_carrier":continue
 g=rev.get(n,read(path))
 for side in 'RL':
  if side=='L' and n.startswith(('ST','bus','servo','case','horn')):continue
  (station if group=='rocker' else a)[side+' '+n]=g if side=='R' else g.mirror((0,1,0))
def hit(g,b):
 x,y=np.array(g.bounding_box()).reshape(2,3);u,v=np.array(b.bounding_box()).reshape(2,3)
 return np.all(y>u+.0001) and np.all(v>x+.0001) and (g^b).volume()>.001
def turn(g,d):return g.translate((-28,0,0)).rotate((0,-d,0)).translate((28,0,0))
for group in [station,a]:
 for i,(n,g) in enumerate(group.items()):
  for l,b in list(group.items())[i+1:]:
   if (n[2:] in rev or l[2:] in rev or n in parts or not n.startswith(('R ','L ')) or not l.startswith(('R ','L '))) and hit(g,b):print('clash',n,l,round((g^b).volume(),3))
with open('sweep.csv','w') as f:
 w=csv.writer(f);w.writerow(['nose_down_deg','floor_mm','moving_vs_stationary'])
 for d in np.arange(-8,8.1,.5):
  moving={n:turn(g,d) for n,g in a.items()}
  issues=[n+'/'+l for n,g in moving.items() for l,b in station.items() if hit(g,b)]
  w.writerow([d,round(34+min(g.bounding_box()[2] for g in moving.values()),3),' '.join(issues)])
# Minimum shell vertex height relative to wheel top plane. A negative value alone does not mean contact.
head=[rev.get(n,read(v/'scene'/(n+'.stl'))) for n in ['20_bezel','22_frame','23_back','21_mask','S23']]
def corners(g):
 return np.array(list(itertools.product(*np.array(g.bounding_box()).reshape(2,3).T)))
verts=np.concatenate([g.to_mesh().vert_properties[:,:3].astype(float) for g in head])
with open('head.csv','w') as f:
 w=csv.writer(f);w.writerow(['nose_down_deg','yaw_deg','conservative_z_gap_to_wheel_top_mm'])
 for d in np.arange(-8,8.1,.5):
  for yaw in range(-25,26,5):
   th,al=np.radians([yaw,d]);x=(verts[:,0]+2)*np.cos(th)-verts[:,1]*np.sin(th)-2
   gap=((x-28)*np.sin(al)+verts[:,2]*np.cos(al)).min()-34
   w.writerow([d,yaw,round(gap,3)])
# Compare head rim against conservative, fully solid wheel cylinders
wheels=[axial(x,0,34.02,y-9.6,y+9.6) for x in [-18,93] for y in [-84,84]]
with open('extremes.csv','w') as f:
 w=csv.writer(f);w.writerow(['pitch','yaw','wheel_gap_mm_capped_at_6'])
 for yaw in range(-25,26,5):
  rim=[item.translate((2,0,0)).rotate((0,0,yaw)).translate((-2,0,0)) for item in head]
  for d in np.arange(-8,8.01,.5):
   rotated=[turn(piece,d) for piece in rim]
   w.writerow([d,yaw,round(min(h.min_gap(g,6) for h in rotated for g in wheels),3)])
