from build import *
def yaw(g,a):
 return g.translate((22,0,0)).rotate((0,0,a)).translate((-22,0,0))
movers={n:g for n,g in lower.items() if scene[n][1]==3}
fixed={n:g for n,g in parts.items() if n in ('26_cowl','29_spindle','28_stop','Tongue','Thrust shim')}
moving={n:g for n,g in parts.items() if n not in fixed}
def lift(g,a):return g.translate((-28,0,0)).rotate((0,-a,0)).translate((28,0,0))
def combine(gs):return M.compose(list(gs))
with open(root/'sweep.csv','w') as f:
 w=csv.writer(f);w.writerow(['yaw','lift','item','other','mm3'])
 for a in range(-7,33):
  for n,g in movers.items():
   v=check(lift(g,a),fixed['26_cowl'])
   if v>.001:w.writerow([0,a,n,'cowl',round(v,3)])
 for angle in range(-25,26):
  for n,g in moving.items():
   rotated=yaw(g,angle)
   for k,h in fixed.items():
    v=check(rotated,h)
    if v>.001:w.writerow([angle,0,n,k,round(v,3)])
   if rotated.bounding_box()[2]>73:continue
   for a in range(-7,33):
    for k in ['06_rear_L','06_rear_R','08_cover_L','08_cover_R','07_rear_trim_L','07_rear_trim_R']:
     v=check(rotated,lift(movers[k],a))
     if v>.001:w.writerow([angle,a,n,k,round(v,3)])
with open(root/'removal.csv','w') as f:
 w=csv.writer(f);w.writerow(['step','mm','part','fixed','mm3'])
 for mode,group,axis,distance in [('front',[-3,-2,-1],(-1,0,0),45),('rear',[2,3],(1,0,0),50),('head',[-3,-2,-1,0,1,2,3],(0,0,1),42)]:
  for n,g in parts.items():
   if meta[n][1] not in group:continue
   for i in range(1,distance+1):
    for k,h in parts.items():
     if meta[k][1] in group:continue
     v=check(g.translate(tuple(i*u for u in axis)),h)
     if v>.001:w.writerow([mode,i,n,k,v])
 for i in range(0,81):
  for n in ('pack','17_cassette'):
   v=check(lower[n].translate((0,0,-i)),fixed['26_cowl'])
   if v>.001:w.writerow(['battery',i,n,'cowl',v])
data=np.loadtxt(root.parent/'rise'/'motion.csv',delimiter=',',skiprows=1)
v=fixed['26_cowl'].to_mesh().vert_properties[:,:3].astype(float)
gap=min(1000*r[20]+np.min(v[:,2]*np.cos(r[2])+(v[:,0]-7)*np.sin(r[2])) for r in data)
print('cowl minimum',gap)
for p in ['intersections','sweep','removal']:
 rows=list(csv.reader(open(root/(p+'.csv'))));print(p,len(rows)-1,rows[1:3])
