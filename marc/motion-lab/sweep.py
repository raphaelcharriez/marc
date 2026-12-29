from pathlib import Path
import csv,math
src=Path('../v3/head/build.py').read_text()
exec(src[:src.index('base=root.parent')])
scene={p.stem:importmesh(p) for p in Path('../v4/mechanical/scene').glob('*.stl')}
def pitch(g,a):return g.translate((-28,0,0)).rotate((0,a,0)).translate((28,0,0))
def overlaps(g,b):
 l,h=np.array(g.bounding_box()).reshape(2,3);u,v=np.array(b.bounding_box()).reshape(2,3)
 return np.all(h>u+.00001) and np.all(v>l+.00001) and (g^b).volume()>.001
fixed={n:g for n,g in scene.items() if not n.startswith(('hub','insert')) and not n.endswith(('_L','_R')) or n.startswith(('10_','13_','ST3215','servo_tail','6804'))}
for k in (-1,1):fixed['bay'+str(k)]=B(3.5,35*k,26,24,-7.5,7.5)
fixed['cell']=B(0,0,63,18,-15.3,-.3)
moving={n:g for n,g in scene.items() if n not in fixed}
def scan(a):
 floor,part=min((pitch(g,-a).bounding_box()[2]+34,n) for n,g in fixed.items())
 hits=[]
 for n,g in moving.items():
  r=pitch(g,a)
  x,y,z,u,v,w=r.bounding_box()
  for j,b in fixed.items():
   X,Y,Z,U,V,W=b.bounding_box()
   if x>=U-.0001 or y>=V-.0001 or z>=W-.0001 or X>=u-.0001 or Y>=v-.0001 or Z>=w-.0001:continue
   if overlaps(r,b):hits.append(n+'/'+j)
 return [a,round(floor,3),part,' '.join(hits)]
if __name__=='__main__':
 with open('sweep.csv','w') as f:
  writer=csv.writer(f);writer.writerow(['pitch_deg','floor_mm','lowest_part','overlaps'])
  for i in range(-100,101):
   row=scan(i/4);writer.writerow(row)
   if i%20==0:print(row[:3],row[3][:100],flush=True)
