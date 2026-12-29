from fit import *
import itertools,zipfile,xml.etree.ElementTree as ET
exec(Path('../P1/layout.py').read_text())
out=Path('kit');out.mkdir(exist_ok=True)
def emit(n,g,flip=False):
 printfile(n,g,flip)
 p=Path('print')/(n+'.stl')
 q=importmesh(p)
 assert len(q.decompose())==1 and q.status()==md.Error.NoError
 (out/p.name).write_bytes(p.read_bytes())
def local(g):return g.translate((0,-74.5,0)).mirror((0,1,-1))
for n in list(arm):
 if '46.5_' in n:del arm[n]
bridge=B(46.5,0,14,26,-2,21)
for y in [-8,8]:
 for z in [-2,16]:
  bridge-=C(46.5,y,2.04,z-.001,z+5.001)
  arm[f'insert_{y}_{z}']=world(ring(46.5,2,1.52,z,z+5,y))
 bridge-=C(46.5,y,1.7,-3,22)
 arm['inboard'+str(y)]=world(C(46.5,y,2.85,-5.45,-3.8)+C(46.5,y,1.5,-3.8,2.2))
 arm['outboard'+str(y)]=world(C(46.5,y,2.85,25,26.65)+C(46.5,y,1.5,17,25))
arm['bridge']=world(bridge)
cover=local(arm['08_cover'])-C(-18,0,4.2,28,30.5)
arm['08_cover']=world(cover)
# right output, coordinates along outboard axis
horn=local(arm['horn'])
for i,(x,y) in enumerate([(21,0),(35,0),(28,7),(28,-7)]):
 horn-=C(x,y,1.05,-20,-15)
 arm['horn_screw'+str(i)]=world(C(x,y,1,-18.1,-4.1)+C(x,y,2,-4.1,-2.5))
arm['horn']=world(horn)
servo=local(slide['ST3215'])
for y in [-10.25,10.25]:
 servo-=C(57,y,1.05,-22,-18)
 slide['case_screw'+str(y)]=world(C(57,y,1,-21.6,-16.6)+C(57,y,2,-16.6,-15))
slide['ST3215']=world(servo)
for i,(x,y) in enumerate([(12.5,9.3),(12.5,-9.3),(46,0),(40,15),(41,-14)]):
 # keeper pilot check only, internal thread engagement omitted
 slide['keeper_screw'+str(i)]=world(C(x,y,.8,-8,-7.8)+M.cylinder(1.15,1,2.15,64).translate((x,y,-7.8)))
def tests():
 for group in (slide,arm):
  rest=dict(group)
  for n in group:
   for j,b in hits(rest.pop(n),rest):print('inside',n,j,b)
 for angle in [-8,0,4]:
  for n,g in arm.items():
   for j,b in hits(tilt(g,angle),slide):print('pivot',angle,n,j,b)
if __name__=='__main__':tests()
