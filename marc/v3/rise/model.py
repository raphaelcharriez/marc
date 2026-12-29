from pathlib import Path
from math import *
import numpy as np, mujoco as mj
from xml.etree import ElementTree as ET
root=Path(__file__).parent
def make(arm=46,offset=0,save=False,rear=65):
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
 xml=ET.tostring(x.getroot(),encoding='unicode')
 if save:(root/'candidate.xml').write_text(xml)
 return mj.MjModel.from_xml_string(xml)
def pose(m,d,q,theta):
 d.qpos[3:7]=[cos(theta/2),0,sin(theta/2),0]
 d.qpos[7]=d.qpos[10]=q
 mj.mj_forward(m,d)
 d.qpos[2]+=.034-d.xpos[3,2]
 mj.mj_forward(m,d)
def eq(m,q):
 d=mj.MjData(m);pose(m,d,q,0)
 gap=d.subtree_com[1]-d.xpos[3]
 t=atan2(-gap[0],gap[2])
 pose(m,d,q,t)
 lever=(d.xpos[2]-d.xipos[1])[0]
 torque=-lever*m.body_mass[1]*9.81/2
 return t,torque
def pitch(d):return 2*atan2(d.qpos[5],d.qpos[3])
if __name__=='__main__':
 for a in [46,36,26,21]:
  for of in [0,10,20,30]:
   m=make(a,of);d=mj.MjData(m);mj.mj_forward(m,d)
   print(a,of,round((d.xpos[3,0]-d.subtree_com[1,0])*1000,1),[(round(degrees(t),1),round(u,3)) for t,u in [eq(m,radians(q)) for q in [0,30]]])
