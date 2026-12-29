p='build.py';s=open(p).read().replace("inner-=C(x,y,r,-7,0);outer-=C(x,y,r,20,26)","""inner-=C(x,y,r,-7,0);outer-=C(x,y,r,20,26)
 if y:inner-=C(x,y,3.15,-7,-3.8)""").replace("for y in [-8,8]:bridge-=C(46.5,y,1.7,-3,22)","""for y in [-8,8]:
 for z1,z2 in [(-3,5),(14,22)]:bridge-=C(46.5,y,2.04,z1,z2)""").replace("C(x,y,1.18,-10,-5)","C(x,y,1.18,-10,-5)+C(x,y,2.2,-7.9,-6)").replace("C(x,y,r,-15 if x==93 else -10,25)","C(x,y,r,-15 if x==93 else 17,25,96)").replace(" h('nut_%s_%s'",""" if x!=93:
  h('reverse_'+str(y),C(x,y,1.5,-3.8,2.2)+C(x,y,2.8,-5.6,-3.8),'steel',-1)
  for z in (-2,16):h('insert_'+str(y)+'_'+str(z),ring(x,2,1.51,z,z+5,y),'brass',2)
  continue
 h('nut_%s_%s'""").replace("C(0,0,2,13,25)","C(0,0,2,13,25,96)").replace("C(x,y,r,-12,-5)","C(x,y,r,-12,-5,96)")
s+="""
fixed=['09_servo_template','ST3215']
with open(root/'sweep.csv','w') as f:
 w=csv.writer(f);w.writerow(['deg','part','stationary','intersection_mm3'])
 for angle in range(-7,33):
  for n,g in parts.items():
   if n in fixed:continue
   a=g.translate((-28,0,0)).rotate((0,0,angle)).translate((28,0,0))
   for k in fixed:
    v=overlaps(a,parts[k])
    if v>.0001:w.writerow([angle,n,k,v])
"""
open(p,'w').write(s)
