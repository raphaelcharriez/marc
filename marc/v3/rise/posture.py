from ctrl import *
import csv
def road(a,o,mu,acc,yaw):
 m=make(a,o);d=mj.MjData(m)
 for s in 'LR':m.geom_friction[m.body(s+'rear').geomadr[0],0]=mu
 sign=np.array([-1,1]);integ=np.zeros(2);data=[]
 for i in range(780):
  t=i*.004
  v=0 if yaw else min(.2,max(0,t-.1)*.45,max(0,.2-acc*(t-1.3)))
  w=yaw*max(0,min(1,t/.4,(1.7-t)/.4))
  goal=v+.084*sign*w
  vel=d.qvel[[7,10]];err=goal-.034*vel;we=w-d.qvel[5]
  integ=np.clip(integ+.004*(err+.065*sign*we)*1.7,-.025,.025)
  u=.21*err+.009*goal+.024*sign*we+integ
  d.ctrl[:2]=np.clip(.167*(np.clip(vel/10.47+u/.167,-1,1)-vel/10.47),-.052,.052)
  d.ctrl[2:]=.025+.09*min(1,t/.4)
  mj.mj_step(m,d,nstep=2)
  data.append([d.xpos[3,0],d.qvel[0],d.qvel[5],max(d.xpos[4,2],d.xpos[7,2])-.034,pitch(d)])
 l=np.array(data)
 return [*l[220:320,1:3].mean(0),max(l[:,3])*1000,max(l[:,4])*57.296,1000*(max(l[325:,0])-l[325,0])]
if __name__=='__main__':
 with open(root/'posture.csv','w') as f:
  w=csv.writer(f);w.writerow('arm aft mu deceleration targetYaw speed yaw rear_gap_mm max_pitch_deg stop_mm'.split())
  for a,o in [(46,0),(28,21),(30,21)]:
   for mu in [.15,.25,.4]:
    for acc,yaw in [(.5,0),(.9,0),(1.5,0),(10,0),(0,.8)]:
     w.writerow([a,o,mu,acc,yaw,*road(a,o,mu,acc,yaw)])
