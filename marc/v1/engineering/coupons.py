"""Open/close test. Axisymmetric cross-sections in mm, printed flat."""
import math, struct, collections
from pathlib import Path
def save(name,path):
 def point(i,j):
  r,z=path[i%len(path)]
  a=2*math.pi*(j%96)/96
  return (r*math.cos(a),r*math.sin(a),z)
 triangles=[]
 for i in range(len(path)):
  for j in range(96):
   a,b,c,d=point(i,j),point(i,j+1),point(i+1,j+1),point(i+1,j)
   triangles.extend([(a,b,c),(a,c,d)])
 edges=collections.Counter((a,b) for tri in triangles for a,b in zip(tri,tri[1:]+tri[:1]))
 assert all(n==1 and edges[b,a]==1 for (a,b),n in edges.items())
 vol=sum(sum(a[i]*(b[i-2]*c[i-1]-b[i-1]*c[i-2]) for i in range(3)) for a,b,c in triangles)/6
 assert vol>0
 with Path(__file__).with_name(name+'.stl').open('wb') as f:
  f.write(struct.pack('<80sI',b'Marc V1 mm',len(triangles)))
  for a,b,c in triangles:
   u=[x-y for x,y in zip(b,a)];v=[x-y for x,y in zip(c,a)]
   n=[u[i-2]*v[i-1]-u[i-1]*v[i-2] for i in range(3)]
   f.write(struct.pack('<12fH',*(x/math.hypot(*n) for x in n),*a,*b,*c,0))
 print(name,len(triangles),round(vol,2))
save('socket',[(1.5,0),(12,0),(12,6),(9,6),(9,3),(1.5,3)])
for gap in [.15,.25,.35]:
 save('lid_'+str(gap),[(1.5,0),(12,0),(12,2),(9-gap,2),(9-gap,4.5),(1.5,4.5)])
