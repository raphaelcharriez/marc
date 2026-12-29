from design import *
parts={**g,**hardware}
base=[n for n in parts if n.startswith(('L ','R ','A8 Guard')) or n in ['A8 Retainer','A8 Tub']]
base+=[n for n in parts if n.startswith('A8 Shelf bracket')]
for n in list(parts):
 if 'clamp' in n:
  base.append(n+' nut')
  parts[n+' nut']=parts[n]^B(-42,0,50,160,-11,-8.35)
  # Nut is stationary. For travel use a separate screw proxy.
  x,y,z,X,Y,Z=parts[n].bounding_box()
  parts[n]=C((x+X)/2,(y+Y)/2,1.5,-15,10)+C((x+X)/2,(y+Y)/2,2.75,10,13)
  parts[n+' nut']-=C((x+X)/2,(y+Y)/2,1.52,-12,-8)
with open('Paths.csv','w') as f:
 w=csv.writer(f);w.writerow(['step','z_mm','moving','fixed','mm3'])
 for stage,items in [('beam',['A8 Tie']),('clamps',[n for n in parts if 'clamp' in n and 'nut' not in n]),('lower',[n for n in parts if n.startswith(('A8 Cradle','A8 Pack','A8 Power','A8 Bus','A8 Drive BEC'))]),('retainers',['Pack bridge','Bay bridge']),('shelf',[n for n in parts if 'bracket' not in n and n.startswith(('A8 S3','A8 Zero','A8 Driver','A8 IMU','A8 Shelf'))]),('lid',['A8 Lid','29_spindle','neck -10','neck 6'])]:
  for n in items:
   for m in base:
    g=parts[n];k=parts[m];x,y=np.array(g.bounding_box()).reshape(2,3);u,v=np.array(k.bounding_box()).reshape(2,3)
    if np.all(y[:2]>u[:2]+.0001) and np.all(v>x+.0001):
     for z in range(1,61):
      if z+x[2]>=v[2]:break
      vol=abs((g.translate((0,0,z))^k).volume())
      if vol>.01:w.writerow([stage,z,n,m,round(vol,3)])
  base+=items
