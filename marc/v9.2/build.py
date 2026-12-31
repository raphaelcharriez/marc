from model import *
beam=g['A8 Tie']
tub=g['A8 Tub']
# Leave rail pads untouched. Relieve central web and shoulders.
beam-=B(-37,0,52,99,-12,-2.5)
beam-=B(-55,0,9,110,8.1,14)
for sign in [-1,1]:
 beam-=B(-42,sign*50,36,10,3.9,14)
 for k in ['motor','encoder']:
  a=g[('R ' if sign==1 else 'L ')+k]
  # conservative convex envelope with radial allowance around actual component
  b=a.minkowski_sum(M.sphere(.5,8))
  tub-=sum((turn(b,q) for q in [-12,-6,0,6,12]),M()).hull()
for n,a in [('A8 Tie',beam),('A8 Tub',tub)]:
 print(n,a.volume(),[round(v.volume(),2) for v in a.decompose()][:10])
 g[n]=a
with open('Sweep.csv','w') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['deg','moving','fixed','overlap_mm3'])
 fixed={k:b for k,b in g.items() if not moving(k)}
 bounds={k:np.array(b.bounding_box()).reshape(2,3) for k,b in fixed.items()}
 for angle in np.arange(-18,18.01,.5):
  for n,a in g.items():
   if not moving(n):continue
   u=turn(a,angle)
   x,y=np.array(u.bounding_box()).reshape(2,3)
   for k,(l,h) in bounds.items():
    if all(x<h-.0001) and all(y>l+.0001):
     v=abs((u^fixed[k]).volume())
     if v>.01:w.writerow([angle,n,k,round(v,3)])
with open('Assembly.csv','w') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['step','neighbor','max_overlap_mm3'])
 for label,a,others in [('beam',beam,['A8 Tub','R inner','L inner','R motor','L motor','R encoder','L encoder']),('lid',g['A8 Lid'],['A8 Tie','R motor','L motor','R inner','L inner'])]:
  for k in others:
   v=max(abs((a.translate((0,0,i))^g[k]).volume()) for i in range(41))
   w.writerow([label,k,round(v,5)])
for n,a in [('Beam',beam),('Tub',tub)]:
 assert len(a.decompose())==1
 Path('geometry').mkdir(exist_ok=True)
 stl(Path('geometry')/(n+'.stl'),a)
