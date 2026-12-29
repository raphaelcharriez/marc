"""Axle spacing jig, flat print. Millimetres. Three adjoining rectangular tiles."""
from math import *
from pathlib import Path
from collections import Counter
from struct import pack
tris=[]
def quad(a,b,c,d):
 tris.extend([(a,b,c),(a,c,d)])
for ix,(x,left,right,r) in enumerate([(0,-11,23,1.65),(46,23,78.5,3.2),(111,78.5,122,1.65)]):
 rim=[]
 for a,b in [((left,-10),(right,-10)),((right,-10),(right,10)),((right,10),(left,10)),((left,10),(left,-10))]:
  for j in range(24):rim.append(tuple(round(l+(h-l)*j/24,6) for l,h in zip(a,b)))
 bore=[]
 for a,b in rim:
  t=atan2(b,a-x);bore.append((x+r*cos(t),r*sin(t)))
 for i in range(len(rim)):
  j=(i+1)%len(rim)
  a,b,c,d=[(*p,0) for p in (rim[i],rim[j],bore[j],bore[i])]
  A,B,C,E=[(*p[:2],4) for p in (a,b,c,d)]
  quad(A,B,C,E);quad(d,c,b,a);quad(c,d,E,C)
  if a[0]!=b[0] or a[0] in (-11,122):quad(a,b,B,A)
edges=Counter((a,b) for t in tris for a,b in zip(t,t[1:]+t[:1]))
assert all(n==1 and edges[b,a]==1 for (a,b),n in edges.items())
vol=0
with Path(__file__).with_name('Axle-spacing.stl').open('wb') as f:
 f.write(pack('<80sI',b'Marc V3 axle spacing tool mm',len(tris)))
 for a,b,c in tris:
  u=[x-y for x,y in zip(b,a)];v=[x-y for x,y in zip(c,a)]
  n=[u[i-2]*v[i-1]-u[i-1]*v[i-2] for i in range(3)]
  vol+=sum(x*y for x,y in zip(n,a))/6
  f.write(pack('<12fH',*(x/hypot(*n) for x in n),*a,*b,*c,0))
assert abs(vol-(133*20-pi*(2*1.65**2+3.2**2))*4)<2
print(len(tris),vol)
