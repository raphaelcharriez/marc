from bench import *
with (out/'smooth.csv').open('w') as f:
 wr=csv.writer(f);wr.writerow('rear_mu mass_shift_mm target_v target_w seed vx yaw'.split())
 for mu in [.08,.15,.25,.4]:
  for dx in [0,.015,.025]:
   m=mj.MjModel.from_xml_string(build('stock_ridge'))
   m.body_ipos[1,0]+=dx
   mj.mj_setConst(m,mj.MjData(m))
   for side in 'LR':
    g=m.body(side+'rear').geomadr[0]
    m.geom_priority[g]=1
   for v,w in [(0,.8),(.12,.65)]:
    r=[trial(m,s,v,w,'pi',1e-6,mu) for s in range(80,86)]
    for s,a in enumerate(r):wr.writerow([mu,dx*1000,v,w,s+80,*a[1:3]])
    print(mu,dx,w,np.mean(r,0)[1:3].round(3))
