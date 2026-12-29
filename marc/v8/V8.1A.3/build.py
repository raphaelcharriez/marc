from base import *
from math import sin,radians
from pathlib import Path
for d in ['stl','scene','hardware']:Path(d).mkdir(exist_ok=True)
fixed={}; moving={}; prints={}; hardware={}
def place(n,g,turn=False,orientation=None):
 assert g.status()==md.Error.NoError and g.volume()>0,n
 (moving if turn else fixed)[n]=g
 if orientation is None:hardware[n]=g
 else:
  assert len(g.decompose())==1,(n,[k.volume() for k in g.decompose()])
  v=g.rotate(orientation);x,y,z,*_=v.bounding_box();v=v.translate((-x,-y,-z))
  prints[n]=v
def Y(x,z,r,a,b):return axial(x,z,r,a,b)
def hexz(x,y,r,a,b):return C(x,y,r,a,b,6).rotate((0,0,0))
def along(g):return g.rotate((-90,0,0))
def sleeve(x,z,a,b,R,r):return Y(x,z,R,a,b)-Y(x,z,r,a-1,b+1)
flat=(0,0,0);down=(180,0,0)
deck=B(37,0,88,132,21,26)
# top datum z 10, top down printing. Leave nut access under each end.
tie=B(-29.3,0,24,136,4.65,10)+B(-29.3,0,10,136,-6.5,5)
tie+=B(-29.3,0,24,111.6,-8,6)
for hand in [-1,1]:
 # Solid flare running into two outside ribs at each socket
 tie+=(B(-29.3,hand*49.9,24,.2,-7,10)+B(-29.3,hand*55.7,31,.2,-7,10)).hull()
 tie+=B(-29.3,hand*61.8,31,12.4,4.65,10)
 for dx in [-14,14]:tie+=B(-29.3+dx,hand*61.8,3,12.4,-7,10)

stop=45*sin(radians(7.5))+4
for sign,side in [(1,'R'),(-1,'L')]:
 def mirror(g):return g if sign==1 else g.mirror((0,1,0))
 def add(n,g,m=False,orient=None):place(side+'_'+n,mirror(g),m,orient)
 face=(-90*sign,0,0);back=(90*sign,0,0)
 # Bench rails. Datum bottom z -34, restraint holes for separate clamps.
 rail=B(24,72,142,7,-34,16)
 for x in [-40,88]:rail-=Y(x,-24,3,67,77)
 rail-=Y(28,0,3.45,67,77)
 rail-=Y(73,0,2.2,67,77)
 # Socket base open towards +Z. Flush clamp pad is proud of side cheeks.
 seat=B(-29.3,62.5,24,12.4,-11,4.65)-B(-29.3,62,10.34,14,-6.8,6)
 
 for x in [-37.3,-21.3]:
  seat-=C(x,62.2,1.7,-13,7)+hexz(x,62.2,3.35,-12,-8.35)
  tie-=C(x,sign*62.2,1.7,4,12)
  add('clamp'+str(x),C(x,62.2,1.5,-15,10)+C(x,62.2,2.75,10,13)+hexz(x,62.2,3.15,-10.75,-8.35))
 rail+=seat

 # Passive fixed shoulder and retaining disc. Spacer pilot slightly shorter than race.
 hub=Y(28,0,9.925,59.65,66.5)+Y(28,0,11.2,66.5,68.5)
 hub-=Y(28,0,2.2,58,70)
 flange=sleeve(28,0,54,59.5,11.2,2.2)
 # Rail has clearance hole. Press-in centering spigot on passive boss.
 hub+=sleeve(28,0,68.5,72,3.32,2.2)
 if sign<0:
  add('hub',hub,False,back);add('flange',flange,False,back)
  add('washer',sleeve(28,0,75.5,76.3,4.5,2.15))
  add('retention',Y(28,0,3.5,50,54)+Y(28,0,2,54,84)+along(C(28,0,4,76.3,81.3,6)))
 else:
  passive=(hub,flange)
  for j,(x,z) in enumerate([(21,0),(35,0),(28,-7),(28,7)]):
   rail-=Y(x,z,1.2,67,77)+Y(x,z,2.3,70.4,77)
   add('hornbolt'+str(j),Y(x,z,1,56.4,70.4)+Y(x,z,2,70.4,72))
  add('boss',org('11_boss'),False,face);add('backer',org('12_backer'),False,back)
  add('horn',org('horn'))
  add('servo',org('ST3215'),True);add('connector',org('bus'),True);add('tail',org('servo_tail'),True)
 add('rail',rail,False,face)
 add('roller',sleeve(73,0,53,68.5,4,2.18),False,back)
 add('stopbolt',Y(73,0,3.5,49,53)+Y(73,0,2,53,83)+along(C(73,0,4,75.5,80.5,6)))
 # carrier
 plate=B(37.5,61,87,11,-20,21)-Y(28,0,13.65,53,69)-Y(28,0,16.10,59.5,68)
 plate-=B(72.5,61,10.5,16,-stop,stop)
 # keeper ring with four flush screw heads
 keeper=B(28,67.375,44,1.45,-17.8,17.8)-Y(28,0,14.1,65,70)
 for j,(x,z) in enumerate([(9,10),(9,-10),(47,10),(47,-10)]):
  plate-=Y(x,z,.85,58,67)
  keeper-=Y(x,z,1.13,66,69)+along(M.cylinder(1.22,1.05,2.27,48).translate((x,-z,66.91)))
  add('keeperbolt'+str(j),Y(x,z,.8,60.06,66.94)+along(M.cylinder(1.12,1,2.12,48).translate((x,-z,66.94))),True)
 if sign==1:
  for j,z in enumerate([-10.25,10.25]):
   plate-=Y(57,z,1.2,54,68)+Y(57,z,2.45,57.9,68)
   add('casebolt'+str(j),Y(57,z,1,52.9,57.9)+Y(57,z,2,57.9,59.5),True)
  # Lower reaction ledge opposite the upper deck pad. Insert the case along Y.
  # lower reaction ledge on deck, so plate can lie flat
 for x in [0,61]:
  deck-=C(x,sign*61,1.7,20,29)
  plate-=C(x,61,1.28,7,23)
  add('deckbolt'+str(x),C(x,61,1.25,10,26)+C(x,61,2.75,26,29),True)
 add('carrier',plate,True,back)
 add('keeper',keeper,True,back)
 add('bearing',org('6804'),True)
# deck cable opening and sight window
deck-=rr(28,0,23,43,36,12,4)
# Reaction cheeks engage long faces of servo with 0.35 mm vertical allowance via upper pad
deck+=B(41,38,38,23,12.71,21.2)
deck+=B(65.35,38,3.7,23,-16.2,21.2)
deck+=B(43.8,38,44,23,-16.2,-12.71)
place('deck',deck,True,down)
place('crossmember',tie,False,down)
# Gauges in print coordinates
gauge=B(0,0,46,40,0,7.5)-C(0,0,16.10,.5,9)-C(0,0,13.65,-1,1)
for x in [-19,19]:
 for y in [-10,10]:gauge-=C(x,y,.85,-1,9)
# Case datum template open at horn with the same screw counterbores
facecheck=B(40,0,49,28,0,6)-C(28,0,10.05,-1,8)
for z in [-10.25,10.25]:facecheck-=C(57,z,1.2,-1,8)+C(57,z,2.45,2.4,8)
# tube-only test represents the seat, tangent to upright wall
coupon=seat+B(-29.3,71.9,26,6.8,-11,11)
coupon=coupon.rotate((-90,0,0))
endcheck=(tie^B(-29.3,61,34,24,-10,12)).rotate(down)
pilot=B(0,0,32,12,0,14)-C(-8,0,.85,3,16)-C(8,0,1.28,1,16)
for n,g in [('key_test',endcheck),('pilot_test',pilot),('seat_test',coupon),('bearing_test',gauge),('case_test',facecheck)]:
 prints[n]=g.translate(tuple(-i for i in g.bounding_box()[:3]))
 stl(Path('stl')/(n+'.stl'),prints[n])
for n,g in {**moving,**fixed}.items():stl(Path('scene')/(n+'.stl'),g)
for n,g in prints.items():stl(Path('stl')/(n+'.stl'),g)
for n,g in zip(['R_manual_hub','R_manual_flange'],passive):
 v=g.rotate((90,0,0));v=v.translate(tuple(-i for i in v.bounding_box()[:3]));prints[n]=v;stl(Path('stl')/(n+'.stl'),v)
