from route import *
allg={**g,**hardware}
def moving(n):
 if n in hardware:return not n.startswith('Passive')
 if n.startswith(('R ','L ')):return n[2:].startswith(('13_','6804','keeper','case','ST','bus','servo'))
 return not ('clamp' in n or n.startswith(('A8 Guard','A8 Tie','A8 Retainer')))
def hinged(a,d):return a.translate((-28,0,0)).rotate((0,d,0)).translate((28,0,0))
def scan(a,b):
 x,y=np.array(a.bounding_box()).reshape(2,3);u,v=np.array(b.bounding_box()).reshape(2,3)
 if np.all(y>u+.001) and np.all(v>x+.001):return abs((a^b).volume())
 return 0
with open('Pitch.csv','w') as f:
 w=csv.writer(f);w.writerow(['angle','part','other','mm3'])
 for d in range(-8,9):
  for n,a in allg.items():
   if not moving(n):continue
   a=hinged(a,d)
   for m,b in allg.items():
    if moving(m):continue
    z=scan(a,b)
    if z>.01:w.writerow([d,n,m,round(z,3)])
with open('Loom.csv','w') as f:
 w=csv.writer(f);w.writerow(['run','diameter_mm','polyline_mm_no_slack','contacts'])
 for n,pts in routes.items():
  r=1.25 if n.startswith('Ear') else 1.75
  a=path(pts,r)
  w.writerow([n,r*2,round(np.linalg.norm(np.diff(pts,axis=0),axis=1).sum(),1),str([m for m,b in allg.items() if scan(a,b)>.01])])
