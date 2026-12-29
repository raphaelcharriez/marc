from design import *
# Right side master, z up
deck=db['14_deck']; rail=db['15_rails']
case=db['10_carrier_R']^B(30,61,90,30,-17,17)
keeper=db['13_keeper_R']^B(30,65,90,10,-17,17)
# Restore old pilot bores outside bearing cut
for x in (16,51):
 for a,b in [(-17,-12.1),(15.6,17)]:
  case+=C(x,61.25,1.32,a,b) ^ B(32,61,50,11,a,b)
case-=C(28,0,16.08,59.5,67,128).rotate((-90,0,0))
case+=B(9,61,18,11,-13.9,4.5)-C(28,0,16.08,59.5,67,128).rotate((-90,0,0))-C(28,0,13.8,55,68,128).rotate((-90,0,0))
case-=C(12.5,-9.3,.85,60.5,67).rotate((-90,0,0)) + C(12.5,9.3,.85,60.5,67).rotate((-90,0,0))
# working clearance above and below moving guide lands
hardware={}
for x in (5,50):
 y=61.25
 case-=C(x,y,5.05,3.4,19)+C(x,y,5.05,-19,-13.9)
 case-=pill(x-(.3 if x==50 else 0),x+(.3 if x==50 else 0),2.22,-19,19).translate((0,y,0))
 for k in (-1,1):
  if x==5:rail+=B(-5,k*60.5,36,12,-20.5,-17.5)
  for a,b,key in [(21,24.4,'deck'),(-20.5,-17.5,'rail')]:
   g=deck if key=='deck' else rail
   if x==50:g+=C(51,k*y,3.4,a,b)
   g-=C(x,k*y,1.65,a-1,b+1)
   if key=='deck':
    deck=g-M.cylinder(1.5,1.3,2.8,64).translate((x,k*y,22.9))
   else:rail=g
   if key=='deck':deck-=C(x,k*y,2.13,20.9,21.6)
   else:rail-=C(x,k*y,2.13,-18.1,-17.4)
 hardware['guide'+str(x)]=ring(x,2,1.55,-18.1,21.6,y)
 hardware['stop'+str(x)]=ring(x,2.85,2.16,5.6,21,y)
 hardware['spring'+str(x)]=ring(x,3.745,3.19,3.4,21,y)
 hardware['bolt'+str(x)]=C(x,y,1.5,-25.6,23.1)+M.cylinder(1.3,1.5,2.8,64).translate((x,y,23.1))
 hardware['nut'+str(x)]=C(x,y,5.5/3**.5,-24.9,-22.5,6)-C(x,y,1.55,-26,-20)
 hardware["spacer"+str(x)]=ring(x,4,1.7,-22.5,-20.5,y)
 hardware["lower"+str(x)]=ring(x,4.35,2.16,-17.5,-16.1,y)
case-=B(0,61,24,20,-20,-13.9)+B(55,61,22,20,-20,-13.9)
keeper-=B(0,61,24,20,-20,-13.9)+B(55,61,22,20,-20,-13.9)
for k in [-1,1]:
 rail-=B(28,k*61,34,15,-22,-17)
for k in (-1,1):
 rail-=M.batch_hull([C(x,k*y,3,-24,-16) for x in [-22,-9] for y in [31,48]])
 deck-=B(-25,k*33,23,27,18,20.8)
for name in ['DRV','IMU']:fixed[name]=fixed[name].translate((0,0,2.3))
fixed.update({'14_deck':deck,'15_rails':rail,'bay':B(3.5,35,26,24,-7.5,7.5)})
db.update({'10_carrier_R':case,'13_keeper_R':keeper})
moving={n:g for n,g in db.items() if n.endswith('_R') or n in ['hub1','insert1']}
def check(z):
 static=dict(fixed)
 for n,g in hardware.items():
  if n.startswith('spring'):g=ring(int(n[6:]),3.745,3.19,3.4+z,21,61.25)
  static[n]=g
 for n,g in moving.items():
  for j,b in hits(g.translate((0,0,z)),static):yield n,j,b
if __name__=='__main__':
 for n,g in hardware.items():
  for j,b in hits(g,fixed):print(n,j,b)
 for n,g in [('case',case),('rail',rail),('deck',deck),('keeper',keeper)]:
  print(n,len(g.decompose()),g.status())
  if n=='case':
   for j,b in hits(g,{m:v for m,v in moving.items() if m!='10_carrier_R'}):print('internal',j,b)
 for z in [-3.6,0,3.6]:
  for err in check(z):print(z,err)

moving['plug_R']=B(-18,29.5,11,12,-4,4)
