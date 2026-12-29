from design import *
allg={**g,**hardware}
def check(A):
 for n,a in A.items():
  if len(a.decompose())!=1 or a.status()!=md.Error.NoError:print('loose',n,[round(x.volume(),3) for x in a.decompose()])
  for m,b in A.items():
   if n>=m:continue
   x,y=np.array(a.bounding_box()).reshape(2,3);u,v=np.array(b.bounding_box()).reshape(2,3)
   if np.all(y>u+.001) and np.all(v>x+.001):
    z=abs((a^b).volume())
    if z>.01:print(n,m,round(z,2))
if __name__=='__main__':check(allg)
