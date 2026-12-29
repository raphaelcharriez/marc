import sys,csv
sys.path.insert(0,'../v3/rise')
from model import *
from giggle import gesture
with open('screen.csv','w') as out:
 w=csv.writer(out);w.writerow(['offset_mm','front_arm_mm','front_pct','margin_mm','pitch_swing_deg','peak_Nm_side','travel_mm','missing_contact_steps','servo_bias_deg'])
 for offset,arm in [(o,a) for o in (21,10,0) for a in range(28,61,2)]:
  m=make(arm,offset);d=mj.MjData(m);mj.mj_forward(m,d)
  gap=(d.xpos[3,0]-d.subtree_com[1,0])*1000
  bias=0
  for i in range(500):
   d.ctrl[2:]=bias;mj.mj_step(m,d)
   bias-=.012*d.qpos[7]
  trace=[];lost=0
  for i in range(1001):
   t=i*.002;pitch,yaw,eye,p=gesture(t)
   d.ctrl[2:]=bias-radians(pitch);mj.mj_step(m,d)
   contacts={m.geom_bodyid[g] for c in d.contact for g in c.geom}
   lost+=int(not {3,4,6,7}.issubset(contacts))
   trace.append([t,degrees(2*asin(d.qpos[5])),yaw,eye,p,d.qpos[0]*1000,max(abs(d.actuator_force[2:]))])
  a=np.array(trace)
  w.writerow([offset,arm,*np.round([100*(1-gap/(arm+65)),gap,np.ptp(a[:,1]),max(a[:,6]),np.ptp(a[:,5]),lost,degrees(bias)],4)])
  if offset==21 and arm==28:np.savetxt('preview.csv',a,delimiter=',',header='seconds,pitch_deg,yaw_deg,eye_scale,pulse,x_mm,torque_Nm')
