from fit import *
out=Path('revised');out.mkdir(exist_ok=True)
def put(n,g):
 print(n,len(g.decompose()),round(g.volume()))
 stl(out/(n+'.stl'),g)
def shift(g):return g.translate((-12.5,0,0))
def hinged(g,d):return g.translate((-28,0,0)).rotate((0,d,0)).translate((28,0,0))
bar=shift(tie)
bolts={p.stem:shift(read(p)) for p in Path('../V8.1A.3/scene').glob('*clamp*.stl')}
seat=shift(read(Path('../V8.1A.3/scene/R_rail.stl'))^B(-29.3,62.5,25,13,-12,5))
# clip away bench rail wall
seat=seat^B(-42,62.4,26,12.2,-12,5)
inner=shapes['R inner']-B(-30,62,13,13,-9,9)
inner+=B(-40,70.25,29,3.5,-11,11)+seat
print('mount overlaps',hits(inner), (inner^bar).volume())
print('bar',hits(bar))
print('bolt',hits(bolts['R_clamp-21.3']))
for n in ['A8 Tub','A8 Lid']:
 def warp(p):
  x,y,z=p
  return (x-12*min(1,max(0,(-x-38)/15)),y,z)
 g=shapes[n].warp(warp)
 relief=B(-41.8,0,33,112,-9,11)
 for d in range(-8,9,2):g-=hinged(relief,d)
 if n=='A8 Tub':
  g,nose=sorted(g.decompose(),key=lambda x:-x.volume())
 else:g+=nose+B(-65,0,2,77,16,20)
 put(n,g)
guard=shapes['A8 Guard 1']-B(-42,62,33,15,-16,16)
for sign in 'RL':
 put(sign+' inner',inner if sign=='R' else inner.mirror((0,1,0)))
 put('A8 Guard '+('1' if sign=='R' else '-1'),guard if sign=='R' else guard.mirror((0,1,0)))
put('A8 Tie',bar)
for n,g in bolts.items():put(n,g)
for n in ['A8 Cradle','A8 Pack']:put(n,shapes[n].translate((0,2,0)))
new={p.stem:read(p) for p in out.glob('*.stl')}
allparts={**{n:get(n) for n in data},**new}
def moving(n):return n not in bolts and (n in data and data[n][0][:2] in ['01','02','03','04','07'])
with open('fit.csv','w') as f:
 w=csv.writer(f);w.writerow(['angle','part','other','overlap_mm3'])
 for d in range(-8,9):
  for n,g in allparts.items():
   for m,k in allparts.items():
    if m==n or m<n or (d and moving(n)==moving(m)):continue
    a=hinged(g,d) if moving(n) else g
    b=hinged(k,d) if moving(m) else k
    x,y=np.array(a.bounding_box()).reshape(2,3);u,v=np.array(b.bounding_box()).reshape(2,3)
    if np.all(y>u+.0001) and np.all(v>x+.0001):
     z=abs((a^b).volume())
     if z>.01:w.writerow([d,n,m,round(z,3)])
