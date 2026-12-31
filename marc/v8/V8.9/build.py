"""V8.9. Run from here after V8.7 extract.py, with V8.4 on PYTHONPATH."""
from pathlib import Path
exec(Path('../V8.8/build.py').read_text().split("exec(src[src.index")[0])
original=adapter
def lug(i,c,lo,hi):
 # Rounded 4.4 radial by 4.6 tangential. +Y from disc into hub.
 a=sum((axial(6.55+x,z,.65+c,lo,hi) for x in [-1.55,1.55] for z in [-1.65,1.65]),M()).hull()
 return a.rotate((0,-45-90*i,0)).translate((28,0,0))
def adapter(p,c=.10):
 a=original(p)
 for i in range(4):
  t=math.radians(45+90*i)
  hole=axial(28+p/2*math.cos(t),p/2*math.sin(t),1.15,58,65)
  a['R 87 disc']+=lug(i,0,59.4,63.5)-hole
  a['R 87 hub']-=lug(i,c,59,63.7)
 return a
exec(src[src.index('for p in [14,13]:'):src.index("with open('Checks.csv'")])
assert all(v<=.001 for n,k,q,v in results)
print(len(results),'checks')
printables={}
with open('Fit.csv','w') as f:
 w=csv.writer(f,lineterminator='\n')
 w.writerow(['PCD','Side gap mm','First contact deg','Insertion max mm3','Measured play deg','Notes'])
 for p in [14,13]:
  for c in [.1,.16]:
   a=adapter(p,c)
   disc,hub=a['R 87 disc'],a['R 87 hub']
   slide=max(abs((hub^disc.translate((0,-j/4,0))).volume()) for j in range(18))
   assert slide<.0001
   lo,hi=0,4
   for _ in range(16):
    m=(lo+hi)/2
    if (turn(disc,m)^hub).volume()>1e-7:hi=m
    else:lo=m
   w.writerow([p,c,round(hi,3),round(slide,6),'',''])
   printables[f'Hub-{p}-{round(c*100)}']=hub.rotate((-90,0,0))
   printables[f'Disc-{p}']=disc.rotate((90,0,0))
with open('Torque.csv','w') as f:
 w=csv.writer(f,lineterminator='\n')
 w.writerow(['Input Nm','Engaged lugs','Tangential N per lug','Average flank MPa','Average root shear MPa'])
 root=lug(0,0,0,1).volume()-math.pi*1.15**2
 for t in [.25,.5,.980665,2.941995]:
  for count in [4,2,1]:
   force=t*1000/(6.55*count)
   w.writerow([t,count,round(force,2),round(force/(4*3.1),2),round(force/root,2)])
exec(src[src.index('for n,a in printables.items():'):].replace('00C-cradle-PETG','00E-dogs-PLA'))
