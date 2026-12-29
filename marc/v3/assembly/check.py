from routes import *
exec(open('../integration/fit.py').read().split('with open(\'clearance')[0].replace("Path('../chassis","Path('../chassis"))
parts.update({k:box(v) for k,v in spec.items()})
for p in Path('../head/scene').glob('*.stl'):
 if p.stem!='26_cowl':parts[p.stem]=read(p)
for k in [-1,1]:
 parts['27_collar']-=M.cylinder(9,1.3,1.3,48,center=True).rotate((90,0,0)).translate((-12,28*k,34))
save('Collar37',parts['27_collar'].translate((22,0,-28.45)))
def tube(pts):
 balls=[M.sphere(.7,12).translate(p) for p in pts]
 return M.batch_boolean([(x+y).hull() for x,y in zip(balls,balls[1:])],md.OpType.Add)
with open('checks.csv','w') as f:
 w=csv.writer(f);w.writerow(['Route','Obstacle','mm3'])
 for n,(c,pts) in routes.items():
  g=tube(pts)
  for k,h in parts.items():
   v=(g^h).volume()
   if v>.001:w.writerow([n,k,round(v,3)])
  parts[n]=g
import json
head=set(json.load(open('../head/scene.json')))-{'26_cowl'}
with open('service.csv','w') as f:
 w=csv.writer(f);w.writerow(['Step','travel mm','sample mm','moving','obstacle','volume mm3'])
 for step,names,direction,travel in [('Rear',{'23_back','C3'},(1,0,0),45),('Cassette',{'17_cassette','Cell'},(0,0,-1),42),('Upper',head|{'cowl','14_deck','IMU','DRV','S3'},(0,0,1),54)]:
  for n in names:
   g=parts[n]
   a=np.array(g.bounding_box()).reshape(2,3)
   delta=np.array(direction)*travel
   a[0]+=np.minimum(0,delta);a[1]+=np.maximum(0,delta)
   for k,h in parts.items():
    if k in names or k in routes:continue
    lo,hi=np.array(h.bounding_box()).reshape(2,3)
    if np.any(a[0]>=hi) or np.any(a[1]<=lo):continue
    for i in range(1,travel+1):
     v=(g.translate(tuple(i*np.array(direction)))^h).volume()
     if v>.001:
      w.writerow([step,travel,i,n,k,round(v,3)]);break
  w.writerow([step,travel,'complete','','',''])
