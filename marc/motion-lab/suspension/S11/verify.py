from prototype import *
def sweep():
 for side in [1,-1]:
  def mirror(g):return g if side==1 else g.mirror((0,1,0))
  static={n:g for n,g in fixed.items() if n!='bay'}
  static['bay']=mirror(fixed['bay'])
  for n,g in hardware.items():
   if not n.startswith('spring'):static[n]=mirror(g)
  for z in [-2.2,-1.1,0,1.1,2.2]:
   for x in [5,50]:static['spring'+str(x)]=mirror(ring(x,3.745,3.19,3.4+z,21,61.25))
   for angle in [-8,-6,-4,-2,0,2,4]:
    errors=[]
    for n,g in moving.items():
     if not n.startswith(('10_','13_','ST3215','servo_tail','6804')):
      g=g.translate((-28,0,0)).rotate((0,angle,0)).translate((28,0,0))
     for j,b in hits(mirror(g.translate((0,0,z))),static):errors.append(n+'/'+j)
    yield side,z,angle,' '.join(errors)
if __name__=='__main__':
 with open('clearance.csv','w') as f:
  w=csv.writer(f);w.writerow(['side','slide','angle','hits'])
  for row in sweep():w.writerow(row);f.flush()
