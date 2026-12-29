"""Only swap the V3.1 head shell mass and nominal head locations. No new control tuning."""
import sys
from pathlib import Path
r=Path(__file__).parent
sys.path.insert(0,str(r.parent/'rise'))
from trials import *
orig=make(28,21)
con=linear(orig,radians(30))
with open(r/'head-mass.csv','w') as f:
 w=csv.writer(f);w.writerow('shell_neck_g total_g front_pct equilibrium_deg pass err_deg clearance_mm travel_mm rpm contact landed_mm touchdown_mps lift_deg_s torque_Nm max_pitch'.split())
 for grams in [140,164,180,200,220,240,260]:
  xml=ET.parse(r.parent/'rise'/'candidate.xml')
  for g in xml.find(".//body[@name='body']").findall('geom'):
   mass=float(g.get('mass'))
   if mass==.164:g.set('mass',str(grams/1000));g.set('pos','.029 0 .092')
   if mass==.168:g.set('pos','.06035 0 .092')
   if mass==.009:g.set('pos','.029 .005 .0565')
   if mass==.0021:g.set('pos','-.00065 0 .092')
   if mass==.003:g.set('pos','.029 '+g.get('pos').split()[1]+' .1355')
  m=mj.MjModel.from_xml_string(ET.tostring(xml.getroot(),encoding='unicode'))
  d=mj.MjData(m);mj.mj_forward(m,d)
  pct=100*(1-(d.xpos[3,0]-d.subtree_com[1,0])/.093)
  trace=cycle(m,con,**params)
  w.writerow([grams,m.body_subtreemass[0]*1000,pct,degrees(eq(m,radians(30))[0]),*score(trace,con)])
