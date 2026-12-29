from pathlib import Path
import sys,zipfile,xml.etree.ElementTree as ET
sys.path.insert(0,'../S11')
from design import *
base=Path(__file__).resolve().parent
out=base/'kit'
src=Path('../S11/plates.py').read_text()
exec(src[src.index('def plate'):src.index("plate('01-Fit'")].replace('>173','>241').replace('y+l<215','y+l<241'))
def emit(name,g,rot=(0,0,0)):
 g=g.rotate(rot)
 assert len(g.decompose())==1,name
 a,b,c,*_=g.bounding_box()
 stl(out/(name+'.stl'),g.translate((-a,-b,-c)))
def part(n):return importmesh(base/'scene'/(n+'.stl'))
def wheel(n):return importmesh(base/'rocker'/('rocker_'+n+'.stl'))
def plate72(n,items):plate(str(base/n),items.split())
# printed coupon with chamfered reference corner on smallest end
g=B(0,0,70,30,0,4)-C(-34,-14,3,-1,6)
for i,x in enumerate([-23,0,23]):
 for y in [-10,10]:g-=C(x,y,1.45+.05*i,-1,5)
 g-=C(x,0,2.8+.05*i,-1,5)
emit('A_grip',g)
pins=B(0,0,8,27,0,2)
for y in [-10,10]:pins+=C(0,y,1.5,1.95,4.85)+M.cylinder(.45,1.5,1.23,48).translate((0,y,4.85))
emit('A_pins',pins)
emit('A_thread',B(0,0,18,14,0,4)-C(0,0,1.025,-1,5))
emit('A_seat',B(0,0,18,14,0,7.9)-C(0,0,1.43,-1,9)-C(0,0,2.8,5,9))
plate72('A-Joint-tests','A_grip A_pins A_thread A_seat')
emit('Hub',wheel('Medallion0'),(90,0,0))
for k in ['R','L']:
 for n,q,r in [('Outer','outer',-90),('Panel','08_cover',90)]:
  g=wheel(q)
  if k=='L':g=g.mirror((0,1,0));r=-r
  emit(k+n,g,(r,0,0))
 plate72('B-'+k+'-side',k+'Outer '+k+'Panel Hub Hub')
for n in ['20_bezel','21_mask','22_frame','23_back','PortPlug(1, 1)','Bridge1','Bridge-1']:
 emit('Plug' if n.startswith('Port') else n,part(n),(0,90 if n.startswith(('23','Port')) else -90,0))
for n in ['26_cowl','27_collar','28_stop','29_spindle','Shoe1','Ear1']:
 emit(n,part(n))
plate72('C-Face','20_bezel Bridge1 Bridge-1')
plate72('D-Black','21_mask')
plate72('E-Frame','22_frame Shoe1 Shoe1')
plate72('F-Back','23_back')
plate72('G-Plugs-TPU','Plug Plug Plug Plug')
plate72('H-Neck','27_collar 28_stop 29_spindle')
plate72('I-Body','26_cowl')
plate72('J-Ears','Ear1 Ear1')
for n in ['14_deck','15_rails','16_post1','17_cassette']:
 emit(n,part(n),(180,0,0) if n=='14_deck' else (0,90,0) if n=='16_post1' else (0,0,0))
plate72('K-Structure','14_deck 15_rails 16_post1 16_post1')
plate72('L-Tray','17_cassette')
emit('Tread',wheel('tire'),(-90,0,0))
emit('Rear',wheel('rear'),(-90,0,0))
emit('Trim',importmesh(Path('scene/rocker_trim.stl')),(-90,0,0))
plate72('M-Treads-TPU','Tread Tread')
plate72('N-Idlers','Rear Rear')
plate72('O-Trim','Trim Trim')
for n in ['01_inner','04_core','11_boss','12_backer','P2_bridge','disc','rear_collar','carrier_R','keeper_R','lock_bottom','lock_top','nut_spacer','lower','stop']:
 emit(n,importmesh(Path('kit')/(n+'.stl')))
plate72('P-Drive-single','01_inner 04_core 11_boss 12_backer P2_bridge disc rear_collar')
plate72('Q-Suspension-single','carrier_R keeper_R lock_bottom lock_bottom lock_top lock_top nut_spacer nut_spacer lower lower stop stop')
emit('NeckTest',ring(0,22,18.58,0,7))
emit('ShaftTest',C(0,0,12.43,0,7))
plate72('R-Neck-tests','NeckTest ShaftTest')
dummy=part('S23')
for n in ['camera0','camera1','camera-1']:
 a=part(n);lo=a.bounding_box();dummy+=a+B(lo[0],(lo[1]+lo[4])/2,2,3,lo[2]+2,lo[5]-2)
if len(dummy.decompose())==1:
 emit('PhoneDummy',dummy,(0,-90,0))
 plate72('S-Dummy','PhoneDummy')
for label,items in [('T-Left-drive','01_inner 04_core 11_boss 12_backer P2_bridge disc rear_collar'),('U-Left-suspension','carrier_R keeper_R lock_bottom lock_bottom lock_top lock_top nut_spacer nut_spacer lower lower stop stop')]:
 left=[]
 for n in items.split():
  name='Left_'+n.replace('_R','')
  emit(name,importmesh(out/(n+'.stl')).mirror((1,0,0)))
  left.append(name)
 plate72(label,' '.join(left))
