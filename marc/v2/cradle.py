"""S23 open fit fixture, screen up. Units mm. Camera end at negative X."""
from itertools import product
from collections import Counter
from pathlib import Path
import struct
X,Y=146.3/2+.45,70.9/2+.45
boxes=[]
def box(x,u,y,v,z,w):boxes.append(((x,y,z),(u,v,w)))
for sign in (-1,1):
 def span(low,high):return sorted((sign*low,sign*high))
 box(-59,59,*span(32,Y+2),0,2.4)
 box(-X-2,X+2,*span(24,28),0,2.4)
 for end in (-1,1):box(*sorted((end*52,end*58)),*span(26,34),0,2.4)
 box(*span(40,48),-33,33,0,2.4)
 for k in (-1,1):
  a,c=sorted((k*12,k*27))
  box(*span(X,X+2),a,c,0,8.4)

 box(43,58,*span(Y,Y+2),2.4,8.4)
def mesh():
 axes=[sorted({b[i] for pair in boxes for b in pair}) for i in range(3)]
 cells=set()
 for lo,hi in boxes:
  cells.update(product(*(range(a.index(l),a.index(h)) for a,l,h in zip(axes,lo,hi))))
 verts={};faces=[]
 for c in sorted(cells):
  for i,k in product(range(3),[-1,1]):
   d=list(c);d[i]+=k
   if tuple(d) in cells:continue
   f=[]
   for u,v in [(0,0),(1,0),(1,1),(0,1)]:
    p=list(c);p[i]+=int(k>0);p[(i+1)%3]+=u;p[(i+2)%3]+=v
    pt=tuple(a[j] for a,j in zip(axes,p))
    f.append(verts.setdefault(pt,len(verts)))
   if k<0:f.reverse()
   faces.extend([(f[0],f[1],f[2]),(f[2],f[3],f[0])])
 return list(verts),faces
if __name__=='__main__':
 V,F=mesh()
 edges=Counter((a,b) for t in F for a,b in zip(t,t[1:]+t[:1]))
 assert all(n==1 and edges[b,a]==1 for (a,b),n in edges.items())
 volume=0
 with Path(__file__).with_name('S23-fit.stl').open('wb') as f:
  f.write(struct.pack('<80sI',b'Marc V2 S23 cradle mm',len(F)))
  for t in F:
   a,b,c=[V[j] for j in t]
   n=[(b[i-2]-a[i-2])*(c[i-1]-a[i-1])-(c[i-2]-a[i-2])*(b[i-1]-a[i-1]) for i in range(3)]
   size=sum(map(abs,n));assert size>0
   volume+=sum(x*y for x,y in zip(a,n))/6
   f.write(struct.pack('<12fH',*(x/size for x in n),*a,*b,*c,0))
 assert volume>0
 print(len(F),'triangles',round(volume/1000,2),'cm3',2*X,2*Y)
