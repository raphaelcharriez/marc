from parts import *
from math import pi,cos,sin
F=Path('revised');F.mkdir(exist_ok=True)
v=Path('../../v7.4');P=Path('../../motion-lab/suspension/P2/scene')
def old(n):
 for p in [v/'scene'/(n+'.stl'),v/'rocker'/('rocker_'+n+'.stl'),P/('rocker_'+n+'.stl'),D/(n+'.stl')]:
  if p.exists():return read(p)
def change(n,g):
 print(n,round(old(n).volume()),round(g.volume()),[round(i.volume(),2) for i in g.decompose()][:7],g.status(),flush=True)
 stl(F/(n+'.stl'),g)
def rect(w,h,r,z,u):
 return M.batch_hull([C(i*(w/2-r),j*(h/2-r),r,z,u,48) for i in [-1,1] for j in [-1,1]])
def head(g):return g.rotate((90,0,0)).rotate((0,0,90)).translate((0,0,92))
def rounded(w,h,r,z,u,t):
 return M.batch_hull([rect(w,h,r,u-.05,u)]+[rect(w-2*t*(1-cos(a)),h-2*t*(1-cos(a)),r-t*(1-cos(a)),z+t-t*sin(a),z+t-t*sin(a)+.03) for a in np.linspace(0,pi/2,13)])
# Skin panels with lands around latches and structural hardpoints
cut=rect(173.8,91.8,21.9,-20,16.5)-B(0,0,220,140,-3,-1.5)
for i in [-1,1]:
 cut-=B(i*81,0,16,48,-24,-14)-B(i*81,0,16,29,8,19)
 cut-=B(i*47,42,40,12,-21,12)
cut-=B(0,-42,66,16,-23,19)
change('22_frame',old('22_frame')-head(cut))
cut=rounded(173.8,91.8,21.9,-34.9,-19,11.9)
for i in [-1,1]:
 cut-=B(i*79,0,15,28,-39,-15)
 cut-=B(i*46,0,1.6,100,-34,-18)
change('23_back',old('23_back')-head(cut.rotate((0,180,0))))
cut=rounded(181.6,91.6,23.8,-44.8,-23.5,10.5)
cut-=rect(154,79,18,-49,-39.2)
for i in [-1,1]:
 cut-=B(i*79,0,14,47,-40,-20)
 for j in [-1,1]:
  cut-=B(i*40,j*39,14,12,-40,-20)
change('20_bezel',old('20_bezel')-head(cut))
def spokes(x,ri,ro,y1,y2,N,w):
 tool=ring(0,ro,ri,y1,y2)
 for j in range(N//2):tool-=B(0,0,ro*2+3,w,y1-1,y2+1).rotate((0,0,j*360/N))
 return tool.translate((x,0,0)).rotate((-90,0,0))
change('rear',old('rear')-spokes(93,8.7,31.8,73,91.5,6,1.85))
tool=spokes(-18,8.8,26.9,74,94,4,2.2)
for j in range(4):tool-=axial(-18+14.5*cos(j*pi/2),14.5*sin(j*pi/2),4.55,70,97)
change('core',old('core')-tool)
def contour(r,y):
 return M.batch_hull([C(x,h,t,y,y+.03,72) for x,h,t in [(-18,0,r),(93,0,r),(32,-6,r+2),(47,-6,r+2)]])
tool=M.batch_hull([contour(18.8,96),contour(18.8,102)]+[contour(15+3.8*cos(j*pi/28),102+3.8*sin(j*pi/28)) for j in range(1,15)])
for x,k in [(-18,1),(93,-1)]:
 tool-=C(x,0,5.7,96,107)+C(x+11*k,0,5,96,107)
 for j in [-10,10]:tool-=C(x,j,3.2,96,107)
for x in [9,45,76]:tool-=B(x,0,1.6,70,96,105)
change('08_cover',old('08_cover')-tool.rotate((-90,0,0)))
for n in ['outer','inner']:
 g=old(n)
 for x,r in ([(1,6),(15,7),(31,6),(63,7),(78,5)] if n=='outer' else [(0,5),(11,4),(63,6),(75,5)]):g-=axial(x,0,r,65,101)
 change(n,g)
# Keep perimeter, narrow intermediate ribs and uncut pivot lands
thin=rr(26,0,4.5,159.6,106.6,44.6,11.8)
# protect both pivot faces, seats, neck boss and longitudinal rib lands
thin-=B(28,0,67,120,-19,18)-B(28,0,70,98,-21,20)
for i in [-1,1]:
 thin-=B(26,i*46.5,49,15,13,17)
 thin-=B(26,i*25,125,1.8,-22,-15)
thin-=C(-2,0,25,23,32)
for n in ['Tub','Lid']:change(n,old(n)-thin)
g=old('Shelf')
for x,y,w,h in [(28,-23,37,16),(11,24,16,11),(45,24,16,18),(63,-22,12,37),(33,1,66,13),(1,-23,5,36)]:
 g-=rr(x,y,15,w,h,6,1.6)
change('Shelf',g)
g=old('Power bay')
for y in [-23,23]:
 g-=B(86,y,17,31,-18,-10)
 for x in [74,98]:g-=rr(x,y,1,6,32,24,2)
change('Power bay',g)
for i in [-1,1]:
 n='Guard '+str(i)
 change(n,old(n)-rr(-23,i*60,0,31,16,26,4))
for i,x in enumerate([-18,93]):
 n='Medallion'+str(i)
 tool=axial(x,0,20.3,107.1,108.65)
 for z in [-10,10]:tool-=axial(x,z,3,106,110)
 change(n,old(n)-tool)
# inward-facing pockets flanking bearing stack
tool=ring(-2,26.6,21,30.3,46)
for k in [-1,1]:
 for x in [-14,10]:tool-=C(x,20*k,4,29,47)
 tool-=C(8,24*k,4.5,29,47)
change('27_collar',old('27_collar')-tool)
for n in ['inner','outer']:
 g=old(n)
 for x0,x1 in ([(-1,38),(55,75)] if n=='outer' else [(-5,13),(56,81)]):
  cut=rr((x0+x1)/2,84,0,x1-x0,40,17,4)
  for X in np.arange(x0+11,x1,14):cut-=B(X,84,2.3,50,-12,12)
  g-=cut
 change(n,g)
# Slotted belly away from the pack, with transverse webs
g=read(F/'Tub.stl')
for x in (-35,-25,-15,-5,5,15,25,35,45,55,65,75,85):
 for y in ([0,26] if x>5 and x<75 else [-26,0,26]):
  g-=rr(x,y,-18.5,6.2,20,6,2.8)
# Continuous carrier-to-wall interface around the servo opening
carrier=read(P/'slider_10_carrier.stl')
for i in (-1,1):
 c=carrier if i==1 else carrier.mirror((0,1,0))
 land=B(30,i*54.6,57,1.8,-16.9,17)-B(38,i*55,53,6,-14,14)
 g+=land+c
change('Tub',g)
# Lighter shelf lattice
g=read(F/'Shelf.stl')
for x in (9,24,38,52,66):
 for y in (-40,41):g-=B(x,y,10,5,13,17)
g-=B(28,24,5,22,13,17)
change('Shelf',g)
# Inside of decorative rear disks, perimeter kept full depth
change('trim',old('trim')-axial(93,0,24,90,92.25))
g=old('Cradle')
for x in (23,40,57):g-=rr(x,-27,-16,12,23,6,2)
change('Cradle',g)
# Closed socket with 0.15 mm fit allowance per face, to be shimmed/bonded after tests
socket=B(-29.3,63.1,10.6,11.4,-7.4,7.4)-B(-29.3,62.9,6.3,11.2,-5.15,5.15)
change('inner',read(F/'inner.stl')+socket)
for i in (-1,1):
 n='Guard '+str(i)
 change(n,read(F/(n+'.stl'))-B(-29.3,63*i,11.3,12.6,-7.75,7.75))
