import math
from math import sin,cos,pi
def rounded(w,h,r,a,b,t):
 layers=[rr(w,h,r,b-.05,b)]
 for j in range(17):
  ang=j*pi/32;u=t*(1-cos(ang));d=a+t-t*sin(ang)
  layers.append(rr(w-2*u,h-2*u,r-u,d,d+.04))
 return M.batch_hull(layers)
def head(g):return g.rotate((90,0,0)).rotate((0,0,90)).translate((-2,0,92))
def rr(w,h,r,a,b):
 return M.batch_hull([C(i*(w/2-r),j*(h/2-r),r,a,b,96) for i in (-1,1) for j in (-1,1)])
# shell follows existing rim and stops short of the acoustic slots
lip=rounded(176,94,23,-44,-32.7,10.7)
lip-=rr(171,89,20.5,-37.95,-31)
lip-=M.batch_hull([rr(141.6+2*d,66.8+2*d,13+d,-44+u,-43.95+u) for u,d in [(0,2.7),(.25,1.6),(1,.6),(2.2,0),(7,0)]])
lip-=rr(147,72.2,15.7,-46,-43.98)
fixed['20_bezel']+=head(lip)
# light pipes above existing 36 mm flanges, shoe and wire apertures
for k in (-1,1):
 def diffuser(t):
  return M.batch_hull([C(0,k*y,r-t,h,h+.08,96) for y,r,h in [(0,14,0),(.3,13.6,4),(2.8,10.8,16),(5.2,7.4,23),(6,5.2,25.7),(6.3,3.2,27),(6.5,1.65,27.6)]])
 dome=diffuser(0)-diffuser(1.45).translate((0,0,-1.2))
 dome-=C(0,0,12.2,-1,2)
 dome+=ring(0,18,12,0,2)
 for j in (-1,1):dome-=C(15*j,0,1.13,-1,4)
 fixed['Ear'+str(k)]=dome.translate((-2,k*47,139))
# rounded chin wraps front and lower edge, untouched rear vent area
nose=M.batch_hull([C(-34,j*46,21,-1,6,96) for j in (-1,1)]+[C(-31,j*46,18,-16,20,96) for j in (-1,1)]+[C(-31,j*45,14,-20,24,96) for j in (-1,1)])
nose=nose^B(-56,0,15,135,-23,27)
fixed['26_cowl']+=nose
# rounded tread from circular sections, leave keyed bore intact
def axial(g):return g.rotate((-90,0,0))
def tyre(x):
 slices=[]
 for k in (-1,1):
  for j in range(15):
   a=j*pi/28;z=84+k*(6.45+3*sin(a))
   slices.append(C(x,0,31+3*cos(a),z-.05,z+.05,160))
 return axial(M.batch_hull(slices))
rot['rear']=rot['rear']^tyre(93)
rot['tire']=(rot['tire']+axial(ring(-18,33.2,32,74.5,93.5))+axial(ring(-18,34.1,32,74.5,93.5)))^tyre(-18)
def contour(r,y):
 # shallow raised arch in the side cover
 return M.batch_hull([C(x,h,t,y,y+.03,96) for x,h,t in [(-18,0,r),(93,0,r),(32,-6,r+2),(47,-6,r+2)]])
cap=M.batch_hull([contour(20,97.5),contour(20,102)]+[contour(15+5*cos(j*pi/28),102+5*sin(j*pi/28)) for j in range(1,15)])
cap-=contour(17.35,96).hull()+M.batch_hull([contour(17.35,96),contour(17.35,104)])
cap-=C(-18,0,4.2,95,105.25)
rot['08_cover']=axial(cap)+(rot['08_cover']^axial(pill(-18,93,16.9,99.6,104.3)))
for n in ['rear','tire','08_cover']:
 g=rot[n];print(n,g.status(),len(g.decompose()),g.bounding_box(),flush=True)
 stl(out/'rocker'/('rocker_'+n+'.stl'),g)
 for m,bounds in hits(g,{m:h for m,h in rot.items() if m!=n}):print('internal',n,m,bounds)
for n in ['20_bezel','26_cowl','Ear1','Ear-1']:
 print(n,len(fixed[n].decompose()),fixed[n].bounding_box(),flush=True)
# lift-off cheeks with open upper/lower air path
for k in (-1,1):
 cheek=rounded(27,48,11,-91.6,-89.4,2.1).rotate((90,0,0)).translate((-26,0,92))
 for dz in [-17,17]:
  cheek+=B(-26,88.8,9,1.6,90+dz,94+dz)
 fixed['Cheek'+str(k)]=cheek if k==1 else cheek.mirror((0,1,0))
