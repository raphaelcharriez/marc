def cross(x1,x2,y,z,r):return C(-z,y,r,x1,x2).rotate((0,90,0))
def panel(x1,x2,w,h,y=0,z=2):return B((x1+x2)/2,y,x2-x1,w,z-h/2,z+h/2)
def rear(w,h,r,a,b):return rr(h,w,r,a,b).rotate((0,90,0)).translate((0,0,2))
plate=rear(112,46,2,70,72.5)
hood=rear(116.6,51,4,70.3,104)-rear(112.8,47.5,2.2,66,101.5)
shell=fixed['26_cowl']
# Independent carrier screws and recessed cover sleeves
for side in [-1,1]:
 y=side*52.9
 for z in (-14,2,18):
  shell+=cross(63.6,70,y,z,4)
  shell-=cross(63.45,71,y,z,1.25)
  plate-=cross(69,73,y,z,1.75)
  seat=72.5 if z==2 else 100
  if z!=2:
   hood+=cross(72.5,102,y,z,4.15)
   hood-=cross(70,105,y,z,1.75)+cross(100,106,y,z,3.35)
  fixed[f'Bolt_{side}_{z}']=cross(seat-(8 if z==2 else 35),seat,y,z,1.2)+cross(seat,seat+1.7,y,z,2.85)
# Tie routes perpendicular to long board edges
for y in (-40,-14):
 for z in (-16.5,21.5):plate-=panel(69,74,4,2,y,z)
for y in (6,38):
 for z in (2.5,22.8):plate-=panel(69,74,4,1.8,y,z)
for y in (12,27):
 for z in (-19,1.9):plate-=panel(69,74,4,1.8,y,z)
# cable access above servos
for y in [-23,23]:
 shell-=panel(60,71,15,6,y,17)
plate-=panel(69,74,11,15,39,-7)
hood-=panel(100,106,12,12,39,-7)
for y in [-42,-35,-28,-21,-14,-7,0,7,14,21,28,35,42]:
 hood-=panel(100,105,3,12,y,12)
for k in [1]:
 for y in [-38,-23,-8,7,22]:
  hood-=B(87,y,15,3,-25,-20)
# place blocks off mounting surface for insulating backing
for n,x in [('Adapter',4),('UBEC',3),('Latch',3)]:fixed['Power_'+n]=fixed['Power_'+n].translate((x,0,0))
fixed['Power_Latch']=fixed['Power_Latch'].translate((0,7,0))
# centerline entry for supply and signal harness
shell-=panel(59,72,10,15,0,-5)
plate-=panel(68,74,10,15,0,-5)
fixed['Power_Button']=B(95,39,13,10,-12,-2)
fixed['Power_Leads']=B(96.5,-27,8,43,-14,19)
fixed['Power_Hood']=hood;fixed['Power_Carrier']=plate;fixed['26_cowl']=shell
rail=fixed['15_rails']
for x in [-37.8,37.8]:
 for y in [-15,15]:
  # hex trap open above. across flats in X
  def hx(af,z0,z1):return C(0,0,af/3**.5,z0,z1,6).rotate((0,0,30)).translate((x,y,0))
  rail+=B(x+(0.23 if x>0 else -0.23),y,6.55,8,-17.65,-15.15)-hx(5.3,-18,-15)
  fixed[f'Nut_{x}_{y}']=hx(5,-17.5,-15.5)-C(x,y,1.1,-18,-15)
  fixed[f'TrayBolt_{x}_{y}']=C(x,y,1.0,-22,-15)+M.cylinder(1.2,2.45,1.25,64).translate((x,y,-23))
fixed['15_rails']=rail
for n in ['15_rails','Power_Carrier','Power_Hood','26_cowl']:
 print('new',n,len(fixed[n].decompose()),fixed[n].status(),flush=True)
# cable chafe sleeve pushes in from the chassis before the carrier is seated
fixed['Power_Grommet']=(panel(62,73,9.8,14.8,0,-5)+panel(61,62.1,13,18,0,-5))-panel(60,74,8.4,13.4,0,-5)
# removable momentary-button pocket, insert from inside
hood+=panel(88,102,15,15,39,-7)-panel(87,105,11,11,39,-7)
fixed['Power_Hood']=hood
# strain relief deck across existing frame for insulated fuse carrier and plug dummy
# align the outboard pedestal inside the front opening
for y in [31,-30]:
 rail+=B(-34,y,14,21,-20.5,-17.5)
 for x in [-39,-29]:
  rail-=B(x,y,1.9,4,-21,-17)
fixed['15_rails']=rail
rail+=B(-34,-30,7,12,-17.6,-6.2)
rail+=B(-34,31,7,12,-17.6,-15.35)
fixed['15_rails']=rail
# nominal routing envelopes for inspection only
exec((out/'harness.py').read_text())
for n,(r,p) in {**powerpaths,**paths(1,0,0),**paths(-1,0,0)}.items():
 stl(out/'routes'/(n+'.stl'),line(p,r))
