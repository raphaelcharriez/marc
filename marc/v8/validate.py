"""V8 pre-CAD screening. Python 3 standard library. Lengths in mm unless noted."""
from math import *
import csv,pathlib
P=pathlib.Path(__file__).resolve().parent
def save(name,header,rows):
 with (P/(name+'.csv')).open('w',newline='') as f:
  w=csv.writer(f);w.writerow(header.split());w.writerows([[round(x,5) if isinstance(x,float) else x for x in r] for r in rows])
# g, x rearward from front axle, z above floor, body rotates, stage
parts=[
 ('Galaxy S23',168,-15.35,126,1,0),('Head shell optics and ears',145,13,125,1,0),
 ('6805 bearing',22,16,65,1,0),('Neck servo',14,16,61,1,0),('Neck spindle and pads',17,16,79,1,0),
 ('Tub deck and hood',151,43,44,1,0),('Side bars and panels pair',81,55,34,0,0),
 ('Front cores and TPU pair',68,0,34,0,0),('Rear wheels pair',44,111,34,0,0),
 ('Drive motors pair',22,0,34,0,0),('Hubs bearings axles',36,57,34,0,0),
 ('Pack',59,58,26,1,0),('Drive BEC',21,90,44,1,0),('Feather driver IMU',11,48,52,1,0),
 ('Logic and neck converters',20,82,50,1,0),('Protection switch and fuses',37,68,40,1,0),
 ('Harness LEDs and plugs',35,40,59,1,0),('Body hardware',25,32,57,1,0),
 ('Fixed blanks',16,46,34,0,1),('ST3215 pair',112,58.5,34,0,2),
 ('6804 pair',34,46,34,0,2),('Pivot mounts horns screws',28,46,34,0,2),
 ('Bus adapter',13,93,42,1,2),('Servo supply reserve',35,83,51,1,2)]
save('mass','allowance grams x_mm z_mm rotates stage_0_shared',parts)
g=9.81; L=111; T=168; R=34; pivot=46
def calc(stage,angle):
 a=radians(angle); m=X=Z=moment=J=0
 for name,w,x,z,b,s in parts:
  if s and s!=stage:continue
  if b:
   u,v=x-pivot,z-R
   x,z=pivot+u*cos(a)-v*sin(a),R+u*sin(a)+v*cos(a)
   moment+=w*g*(x-pivot)*1e-6;J+=w*(u*u+v*v)*1e-9
  m+=w;X+=w*x;Z+=w*z
 return m,X/m,Z/m,1-X/m/L,abs(moment),J
turn=[];poses=[]
for s in (1,2):
 m,x,z,f,*_=calc(s,0);print(s,m,x,z,f)
 for kg,front in [(m/1000,f),(1.2,.68),(1.25,.65)]:
  for mu in (.25,.5,.8):
   for rr in (0,.03):
    W=kg*g;F=mu*(1-front)*W
    D=F*L/T+rr*W/2
    tau=D*R/1000; frac=tau/(1.7*.0980665)
    current=.07+.60*frac; grip=hypot(2*D,F)/(front*W)
    turn.append((s,kg,front,mu,rr,tau,frac,current,grip,current<=.67*.25,frac>.65))
 for a in ([0] if s==1 else [-10,-5,-3,0,3,5,10]):
  m,x,z,f,M,J=calc(s,a)
  # symmetric acceleration/deceleration for rest-to-angle in 0.25 s
  alpha=4*abs(radians(a))/.25**2
  peak=max(M,calc(s,0)[4])+J*alpha
  if s==1:M=J=peak=0
  poses.append((s,a,m,x,z,f,g*x/z,M,J,peak/2,2.5*peak, -61.35*sin(radians(a))+92*(cos(radians(a))-1)))
save('turns','stage kg front_share rear_mu rolling_Crr Nm_each stall_fraction A_each min_front_mu within_25pct_current over_65pct_torque',turn)
save('pitch','stage deg g x_mm z_mm front_share tip_decel_m_s2 static_Nm_total point_J_kgm2 equal_peak_Nm_each single_2p5x_Nm phone_dz_mm',poses)
save('mismatch','difference_deg end_to_end_height_error_mm',[(a,L*sin(radians(a))) for a in (.25,.5,1,2,5,10)])
power=[]
for label,drive,logic,neck,servo in [('rolling example',.3,.35,.2,0),('S1 stress',1.34,2,1.5,0),('S2 simultaneous screen',1.34,2,1.5,5.4)]:
 for vin in (10.5,11.1,12.6):
  watts=6*drive+5*logic+4.8*neck+10*servo
  power.append((label,vin,drive,logic,neck,servo,watts,watts/.9/vin,watts/9))
save('power','case input_V drive_A logic_A neck_A rocker_A output_W input_A loss_W',power)
assert abs(calc(1,0)[0]-sum(r[1] for r in parts if r[-1]!=2))<1e-6
assert all(abs(r[3]/L+r[5]-1)<1e-8 for r in poses)
assert all(r[5]>0 and r[6]<1 for r in turn)
assert abs(turn[1][5]-turn[0][5]-.03*turn[0][1]*g*.034/2)<1e-8
