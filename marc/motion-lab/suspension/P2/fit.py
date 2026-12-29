import sys
sys.path.insert(0,'../S11')
from prototype import *
arm={p.stem:world(importmesh(p)) for p in Path('../P1/scene').glob('*.stl') if not p.stem.startswith(('tab','clamp'))}
arm.update({n:db[n+'_R'] for n in ['11_boss','12_backer','horn','08_cover']})
slide={n:db[n+'_R'] for n in ['ST3215','6804','servo_tail','10_carrier','13_keeper']}
slide['bus']=B(42,16,6,14,-10,10).translate((0,0,0))
def tilt(g,a):return g.translate((-28,0,0)).rotate((0,a,0)).translate((28,0,0))
def report():
 for a in [-8,0,4]:
  for n,g in arm.items():
   for j,b in hits(tilt(g,a),slide):print(a,n,j,b)
 for n,g in arm.items():
  if n!='08_cover':
   for j,b in hits(g,{'cap':arm['08_cover']}):print(n,j,b)
 for z in [-2.2,0,2.2]:
  for n,g in slide.items():
   for j,b in hits(g.translate((0,0,z)),{**fixed,**hardware}):print(z,n,j,b)
if __name__=='__main__':report()
