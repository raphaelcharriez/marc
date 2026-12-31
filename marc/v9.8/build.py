from fit import *
parts={'Tub':'A8 Tub','Saddle':'Saddle','Dummy':'A8 Pack','Lead':'85 rocker lead','Reserve':'Regulator reserve'}
parts.update({k:k for k in new})
Path('geometry').mkdir(exist_ok=True)
for tag,k in parts.items():
 a=g[k]
 assert len(a.decompose())==1
 stl(Path('geometry')/(tag+'.stl'),a)
 print(tag,list(hits(a,[k])))
for a in [tray,g['Regulator reserve']]:
 print('saddle lift max',max(abs((strap.translate((0,0,i/2))^a).volume()) for i in range(61)))
for x in (-6,77):print('head',list(hits(C(x,-45,3,9,11.4))))
with open('Sweep.csv','w') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['deg','moving','fixed','overlap_mm3'])
 fixed={k:b for k,b in g.items() if not moving(k)}
 bounds={k:np.array(b.bounding_box()).reshape(2,3) for k,b in fixed.items()}
 for angle in np.arange(-12,12.01,.5):
  for n,a in g.items():
   if n not in parts.values():continue
   u=turn(a,angle)
   x,y=np.array(u.bounding_box()).reshape(2,3)
   for k,(l,h) in bounds.items():
    if all(x<h-.0001) and all(y>l+.0001):
     v=abs((u^fixed[k]).volume())
     if v>.01:w.writerow([angle,n,k,round(v,3)])
removed=['Battery','A8 S3 Zero','A8 Shelf','A8 Zero clearance','A8 Lid','27_collar','29_spindle','shim','SG92R','28_stop','6805','Tongue','22_frame','23_back','Wire Logic','Wire Motor L','85 logic lead','85 rocker lead','Saddle','A8 Pack']
removed.extend(k for k in g if k.startswith(('shelf (','lid (','neck ','collar (','stop ')))
for n,a in [('pack',pack),('saddle',strap)]:
 swept=M()
 for piece in a.decompose():
  swept+=M.batch_boolean([(piece.translate((0,0,i))) for i in range(61)],md.OpType.Add)
 print(n,'lift 1 mm samples',list(hits(swept,removed)))
print('tool',list(hits(tool)))
with open('Routes.csv','w') as f:
 w=csv.writer(f,lineterminator='\n')
 w.writerow(['mock','centerline_mm','diameter_mm','waypoints_mm'])
 for n,p in paths.items():
  w.writerow([n,round(np.linalg.norm(np.diff(p,axis=0),axis=1).sum(),1),4 if n=='Battery' else 2.5,p])
