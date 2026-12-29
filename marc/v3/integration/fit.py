from pathlib import Path
import numpy as np, manifold3d as md, csv,struct
M=md.Manifold
def read(p):
 t=np.fromfile(p,dtype='3f4,(3,3)f4,u2',offset=84)['f1'].reshape(-1,3)
 v,f=np.unique(t,axis=0,return_inverse=True)
 g=M(md.Mesh(v.copy(),f.reshape(-1,3).astype('uint32')))
 assert g.status()==md.Error.NoError,p
 return g
def save(name,g):
 m=g.to_mesh()
 with open(name+'.stl','wb') as out:
  out.write(struct.pack('<80sI',b'Marc 3.6 dummy',len(m.tri_verts)))
  for tri in m.tri_verts:
   a,b,c=m.vert_properties[tri,:3]
   n=np.cross(b-a,c-a)
   out.write(struct.pack('<12fH',*(n/np.linalg.norm(n)),*a,*b,*c,0))
parts={p.stem:read(p) for p in Path('../chassis/scene').glob('*.stl') if p.stem!='pack'}
parts['cowl']=read('../head/scene/26_cowl.stl')
spec={'Cell':(0,0,-7.8,63,18,15),'UBEC':(0,0,6.25,50,17,10),'UART':(50,0,1.5,18,42,33),'Protection':(-24,35,0,26,24,15),'Fuses':(-24,-35,0,26,24,15)}
def box(s):return M.cube(s[3:],True).translate(s[:3])
parts["14_deck"]=parts["14_deck"]-box((0,0,19.2,54,24,1.6))
parts["S3"]=parts["S3"].translate((0,0,1.5))
save("Deck36",parts["14_deck"].rotate((180,0,0)).translate((0,0,24.4)))
with open('clearance.csv','w') as f:
 w=csv.writer(f)
 w.writerow(['Dummy','Part','Intersection mm3','Gap mm capped at 5'])
 for name,s in spec.items():
  g=box(s)
  for k,h in parts.items():
   v=(g^h).volume()
   assert v<1e-5,(name,k,v)
   gap=g.min_gap(h,5)
   if gap<5:w.writerow([name,k,round(v,5),round(gap,3)])
  save(name,M.cube(sorted(s[3:],reverse=True)))
  parts[name]=g
from decimal import Decimal as D
rows=list(csv.reader(open('../electrical/purchase.csv')))
def change(i,name,c,url=''):
 rows[i-1][1:]=[name,1,c,'Catalog reference' if url else 'Allowance',url,c]
change(5,'Adafruit 4503 LSM6DS3TR-C','9.95','https://www.adafruit.com/product/4503')
change(19,'Hobbywing UBEC Air V2 5A set to 5V','13.99','https://www.helidirect.com/collections/hobbywing/products/hobbywing-5-0-7-4v-5a-15a-ubec-air-v2-2-8s')
change(25,'2S standard LiPo within gauge incl wrap','14.99')
change(26,'Compatible 2S balance charger and supply','25.00')
with open('budget.csv','w') as f:
 w=csv.writer(f)
 w.writerow(rows[0])
 b=l=D(0)
 for i in range(2,31):
  if i in [20,27]:continue
  r=rows[i-1]
  if i in [25,26,29,30]:
   l+=D(r[-1])
   r[0]='Mobile'
  else:
   b+=D(r[-1])
   r[0]='Fixture'
  w.writerow(r)
 for k,v in [('Fixture subtotal',b),('Mobile additions',l),('Complete',b+l)]:
  print(k,v)
  w.writerow([k,'','','','','',v])
with open('positions.csv','w') as f:
 w=csv.writer(f)
 w.writerow(['Part','X','Y','Z','Length','Width','Height'])
 for k,s in spec.items():w.writerow([k,*s])
with open('harness.csv','w') as f:
 w=csv.writer(f)
 for r in csv.reader(open('../electrical/harness.csv')):
  if r[0]=='J10':
   if r[1]=='8':continue
   r[3]=['VIN','IMU GND','SCL','SDA','DO','CS','INT1'][int(r[1])-1]
  if r[2]=='6V':r[2]='5V shared UBEC'
  if r[2]=='9V':r[2]='Protected 2S bus / 7.4 V fixture'
  w.writerow(r)
for p in Path('.').glob('*.stl'):assert read(p).volume()>0
assert (parts['S3']^parts['14_deck']).volume()<1e-5
