from integrate import *
printfile.__globals__["root"]=Path(".")
for d in ("print","scene"):Path(d).mkdir(exist_ok=True)
import shutil
top=importmesh(Path('../S11/scene/top.stl'))
bottom=importmesh(Path('../S11/scene/bottom.stl'))
top+=B(27.5,18,59,72,21,24.4)+B(27.5,14,59,64,24.4,27)
for x in (7,48):
 for y in (-10,5):top-=C(x,y,2.3,20,28)
for n,g in [('bench_top',top),('bench_bottom',bottom)]:
 assert not list(hits(g,hardware))
 for z in [-2.2,0,2.2]:
  for a in range(-8,5):
   for j,b in hits(g,{**{k:v.translate((0,0,z)) for k,v in slide.items()},**{k:tilt(v,a).translate((0,0,z)) for k,v in arm.items()}}):raise ValueError((n,j,z,a,b))
emit('P2_bridge',bridge)
emit('P2_cover',cover,True)
emit('P2_top',top)
for n in ['11_boss','12_backer']:emit(n,local(arm[n]),n=='11_boss')
gauge=ring(0,10,3.35,0,2)
for x,y in [(7,0),(-7,0),(0,7),(0,-7)]:gauge-=C(x,y,1.18,-1,3)
emit('horn_check',gauge)
coupon=B(0,0,34,12,0,8)
for i,x in enumerate((-11,0,11)):coupon-=C(x,0,1.98+.06*i,2,9)
emit('insert_check',coupon)
for n in 'carrier_R keeper_R stop lower nut_spacer lock_top lock_bottom bench_bottom'.split():
 shutil.copy('../S11/kit/'+n+'.stl',out)
for n in '01_inner 02_outer 04_core 05_TPU 06_rear rear_collar disc fit'.split():
 shutil.copy('../P1/stl/'+n+'.stl',out)
plate('A-Gauges',['horn_check','insert_check','fit','disc'])
plate('B-Integration',['P2_cover','P2_top','P2_bridge','11_boss','12_backer'])
plate('C-Suspension',['carrier_R','keeper_R','bench_bottom']+['stop','lower','nut_spacer','lock_top','lock_bottom']*2)
plate('D-Drive',['01_inner','02_outer','04_core','06_rear','rear_collar'])
plate('E-TPU',['05_TPU'])
for group,pieces in [('fixed',dict(hardware,top=top,bottom=bottom)),('slider',slide),('rocker',arm)]:
 for n,g in pieces.items():stl(Path('scene')/(group+'_'+n+'.stl'),g)
