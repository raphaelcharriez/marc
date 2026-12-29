import csv,itertools
from pathlib import Path
from math import *
import numpy as np, mujoco as mj
from xml.etree import ElementTree as ET
root=Path(__file__).parent/'../../v3/rise'
def make(arm=46,offset=0,save=False,rear=65,shift=0):
 x=ET.parse(root.parent/'lift.xml')
 b=x.find(".//body[@name='body']")
 def move(obj,mm):
  p=list(map(float,obj.get('pos','0 0 0').split()))
  p[0]+=mm*.001
  obj.set('pos',' '.join(map(str,p)))
 for geom in b.findall('geom'):
  if geom.get('mass')=='0.055':move(geom,-offset)
 for s in 'LR':
  bar=b.find(f"body[@name='{s}bar']")
  move(bar,-offset)
  # Rebuild both ends relative to new pivot
  for g in list(bar.findall("geom"))[1:]+[bar.find(f"body[@name='{s}front']")]:move(g,arm-46)
  move(bar.find(f"body[@name='{s}rear']"),65-rear)
  cover=bar.find("geom");move(cover,(arm-rear+19)/2);cover.set("size",f"{(arm+rear+40)/2000} .006 .02")
  bar.find("body[@name='"+s+"rear']/geom").set('friction','.25 .002 .0001')
 for g in b.findall("geom"):
  if float(g.get("pos").split()[2])>.04:move(g,-shift)
 xml=ET.tostring(x.getroot(),encoding='unicode')
 if save:(root/'candidate.xml').write_text(xml)
 return mj.MjModel.from_xml_string(xml)
def trial(a,o,shift,mu,acc,yaw):
 m=make(a,o,shift=shift)
 d=mj.MjData(m);mj.mj_forward(m,d)
 gap=1000*(d.xpos[3,0]-d.subtree_com[1,0])
 for s in 'LR':m.geom_friction[m.body(s+'rear').geomadr[0],0]=mu
 sign=np.array([-1,1]);integ=np.zeros(2);data=[];bias=0
 for i in range(500):
  d.ctrl[2:]=bias;mj.mj_step(m,d);bias-=.012*d.qpos[7]
 idx=[m.joint(s+'drive').dofadr[0] for s in 'LR']
 for i in range(725):
  t=i*.004;scale=max(0,min(1,t/.45,1-acc*(t-1.5)/.2))
  goal=(.2+.084*sign*yaw)*scale
  vel=d.qvel[idx];err=goal-.034*vel;we=yaw*scale-d.qvel[5]
  integ=np.clip(integ+.004*(err+.065*sign*we)*1.7,-.025,.025)
  u=.21*err+.009*goal+.024*sign*we+integ
  d.ctrl[:2]=np.clip(.167*(np.clip(vel/10.47+u/.167,-5/6,5/6)-vel/10.47),-.052,.052)
  mj.mj_step(m,d,nstep=2)
  data.append([*d.xpos[3,:2],np.linalg.norm(d.qvel[:2]),d.qvel[5],1000*(max(d.xpos[4,2],d.xpos[7,2])-.034),np.linalg.norm(d.qvel[:2])*.004])
 l=np.array(data)
 return np.round([100*(1-gap/(a+65)),gap,*l[250:375,2:4].mean(0),max(l[375:,4]),1000*sum(l[375:,5]),l[-1,2]],5)
with open('drive.csv','w') as f:
 w=csv.writer(f);w.writerow('arm offset head_shift mu decel targetYaw front_pct margin_mm speed yaw rear_gap_mm path_after_brake_mm final_speed'.split())
 for (a,o,h),mu,acc,yaw in itertools.product([(28,21,0),(36,0,0),(46,10,0),(56,21,0),(46,21,20)], [.15,.25,.4],[.5,1.5],[0,.65,-.65]):
  w.writerow([a,o,h,mu,acc,yaw,*trial(a,o,h,mu,acc,yaw)])
