from drive import *
# Fit samples for bearing seat, M3 captive nut and axle sleeve
coupon=B(0,0,68,20,0,6)
for i,x in enumerate((-24,-7,10)):
 coupon-=C(x,0,6.525+.025*i,.95,7)+C(x,0,4,-1,2)
coupon-=C(26,4,5.75/math.sqrt(3),3.5,7,6)+C(26,4,1.7,-1,4)+C(26,-5,2.15,-1,7)
emit('fit',coupon)
plate('00-Fit',['fit','disc'])
plate('01-Rigid',['01_inner','02_outer','04_core','06_rear','vise_tab','03_bridge','rear_collar','bridge_collar','bridge_collar'])
plate('02-Tread',['05_TPU'])
# print polymer shims only as dimension gauges
for label,length in [('face',2),('center',9)]:
 emit(label,ring(0,2.5,2.05,0,length))
plate('03-Spacer-gauges',['face']*3+['center'])
def errors(moving,stationary):
 for n,g in moving.items():
  for k,b in hits(g,stationary):yield n+' vs '+k
with open('checks.csv','w') as file:
 w=csv.writer(file);w.writerow(['test','angle_deg','collisions'])
 allparts={**body,**spin,**rear}
 static=[]
 for n in list(allparts):static.extend(errors({n:allparts.pop(n)},allparts))
 print('static',static)
 w.writerow(['assembly',0,' '.join(static)])
 for name,group,x in [('drive',spin,F),('idler',rear,R)]:
  for a in range(0,360,5):
   moved={k:v.translate((-x,0,0)).rotate((0,0,a)).translate((x,0,0)) for k,v in group.items()}
   err=list(errors(moved,body))
   w.writerow([name,a,' '.join(err)])
   if err:print(name,a,err)
