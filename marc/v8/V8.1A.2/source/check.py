from build import *
def hit(g,b):
 x,y=np.array(g.bounding_box()).reshape(2,3);u,v=np.array(b.bounding_box()).reshape(2,3)
 return np.all(y>u+.0001) and np.all(v>x+.0001) and (g^b).volume()>.001
def tilt(g,d):return g.translate((-28,0,0)).rotate((0,-float(d),0)).translate((28,0,0))
def scan(F,M):
 return [(i,j) for i,x in F.items() for j,y in M.items() if hit(x,y)]
manual={n:g for n,g in fixed.items() if not n.startswith(('R_horn','R_boss','R_backer'))}
manual.update(R_washer=fixed["L_washer"].mirror((0,1,0)),R_manual_hub=passive[0],R_manual_flange=passive[1],R_retention=fixed['L_retention'].mirror((0,1,0)))
bare={n:g for n,g in moving.items() if not n.startswith(('R_servo','R_connector','R_tail','R_casebolt'))}
with open('checks.csv','w') as f:
 w=csv.writer(f);w.writerow(['variant','angle_deg','pairs','gap_low_mm','gap_high_mm'])
 for mode,F,Q in [('manual',manual,bare),('servo',fixed,moving)]:
  for group in [F,Q]:
   rest=group.copy()
   for n in group:
    x=rest.pop(n)
    for j,y in rest.items():
     if hit(x,y):raise ValueError('static',mode,n,j,(x^y).volume())
  for d in np.arange(-8,8.001,.25):
   issues=scan({n:tilt(g,d) for n,g in Q.items()},F)
   assert sorted(issues)==([] if abs(d)<=7.5 else [(i+"_carrier",i+"_roller") for i in "LR"]), (d,issues)
   w.writerow([mode,d,str(issues),stop-4-45*sin(radians(d)),stop-4+45*sin(radians(d))])
   if issues and abs(d)<=7.5:print('sweep',mode,d,issues)
# Axial driver corridors starting at head faces, before final installed joints
tools=[]
def tool(label,t,targets):
 collisions=[k for k,g in targets.items() if hit(t,g)]
 tools.append((label,' '.join(collisions)))
for j,z in enumerate([-10.25,10.25]):tool('case'+str(j),Y(57,z,1.95,59.55,104),moving)
for sg,side in [(1,'R'),(-1,'L')]:
 flip=lambda g:g if sg>0 else g.mirror((0,1,0))
 for j,(x,z) in enumerate([(9,10),(9,-10),(47,10),(47,-10)]):tool(side+' keeper'+str(j),flip(Y(x,z,1.85,68.12,112)),moving)
 for x in [0,61]:tool(side+' deck '+str(x),C(x,61*sg,2.7,29.1,70),moving)
 for x in [-37.3,-21.3,-29.3]:tool(side+' tie '+str(x),C(x,62.2*sg,2.7,13.1,55),{**fixed,**moving})
 tool(side+' stop bolt from inside',flip(Y(73,0,2.4,-28,48.95)),{**moving,**fixed})
for j,(x,z) in enumerate([(21,0),(35,0),(28,-7),(28,7)]):tool('horn'+str(j),Y(x,z,1.9,72.1,115),{**moving,**fixed})
tool('center retainer',Y(28,0,2.7,58.6,116),{**moving,**fixed})
tool('passive before deck',Y(28,0,2.6,-49.95,0),manual)
# Sweep the full case proxy through open side of cradle before the left pivot is fitted.
for dy in range(-56,1,2):
 tool('servo insertion '+str(dy),org('ST3215').translate((0,dy,0)),{k:g for k,g in bare.items() if k.startswith('R_') or k=='deck'})
with open('access.csv','w') as f:
 w=csv.writer(f);w.writerow(['operation','blocked_by']);w.writerows(tools)
assert not any(v for k,v in tools),[(k,v) for k,v in tools if v][:3]
