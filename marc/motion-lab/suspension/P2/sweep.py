from integrate import *
def sweep():
 for side in (1,-1):
  def mirror(g):return g if side==1 else g.mirror((0,1,0))
  for z in (-2.2,-1.1,0,1.1,2.2):
   frame={**fixed,'bay':mirror(fixed['bay'])}
   frame.update({n:mirror(g) for n,g in hardware.items() if not n.startswith('spring')})
   for x in [5,50]:frame['spring'+str(x)]=mirror(ring(x,3.745,3.19,3.4+z,21,61.25))
   def moved(g):return mirror(g.translate((0,0,z)))
   carrier={n:moved(g) for n,g in slide.items()}
   err=[n+'/'+k for n,g in carrier.items() for k,b in hits(g,frame)]
   for a in range(-8,5):
    yield side,z,a,' '.join(err+[n+'/'+k for n,g in arm.items() for k,b in hits(moved(tilt(g,a)),{**frame,**carrier})])
if __name__=='__main__':
 with open('sweep.csv','w') as f:
  w=csv.writer(f);w.writerow(['side','stroke_mm','rocker_deg','hits'])
  for row in sweep():w.writerow(row);f.flush()
