from learn import *
import multiprocessing as mp
out=Path('evolution')
variants=list(itertools.product([-4,0,4],[-6,0,6],[.15,.25,.4]))
def build(v):
 delta,shift,mu=v
 a=make(46+delta,21+delta,rear=65-delta,shift=20)
 import tempfile
 with tempfile.TemporaryDirectory() as folder:
  path=folder+'/base.xml'
  mj.mj_saveLastXML(path,a)
  tree=ET.parse(path)
  g=next(g for g in tree.iter('geom') if g.get('mass')=='0.082')
  g.set('pos',f'{.009+shift/1000} 0 0')
  return mj.MjModel.from_xml_string(ET.tostring(tree.getroot(),encoding='unicode'))
def episode(a,mu,p,scale=1,V=5,delay=1,frames=None):
 for j in (4,7):a.geom_friction[a.body_geomadr[j],0]=mu*scale
 d=mj.MjData(a);bias=.019
 for i in range(60):
  d.ctrl[2:]=bias;mj.mj_step(a,d,nstep=5);bias-=.055*d.qpos[7]
 neutral=mj.MjData(a);mj.mj_forward(a,neutral)
 basis=np.diag([-1.,-1.,1.]);offset=np.array([7.,0.,-34.])
 start=d.qpos[:2].copy()
 hist=[[0,0,bias,bias]]*delay;data=[]
 T=np.arange(160)*.02
 wave=np.tanh(np.sin(T[:,None]*np.clip(p[:4],1,14)+p[4:8])*p[8:12]+p[12:16])
 for i,t in enumerate(T):
  env=max(0,min(1,t*6,(2.85-t)*3))
  speed,turn,tilt,twist=wave[i]*env*[.20,2.3,5,4]
  turn-=p[16]*d.qvel[5];speed-=p[17]*d.qvel[0]
  motor=[]
  for index,sign in zip(wheel,[-1,1]):
   want=(speed+sign*.084*turn)/.034
   motor.append(clamp(want/10.472+.095*(want-d.qvel[index])+.1*sign*(turn-d.qvel[5]),-V/6,V/6))
  hist.append(motor+[bias-radians(clamp(tilt+sign*twist-1.5*env,-8,4)) for sign in (1,-1)])
  l,r,u,w=hist.pop(0)
  d.ctrl[:2]=np.clip(.1667*(np.array([l,r])-d.qvel[wheel]/10.472),-.052,.052)
  d.ctrl[2:]=[u,w];mj.mj_step(a,d,nstep=10)
  yaw,pitch=angles(d)
  gap=np.maximum(0,1000*d.xpos[[3,4,6,7],2]-34)
  data.append([yaw,pitch,*((d.qpos[:2]-start)*1000),max(gap),gap[0]+gap[3]-gap[1]-gap[2],max(abs(d.actuator_force[2:]))])
  if frames is not None and i%2==0:
   frame={}
   for j in range(1,8):
    R=basis@d.xmat[j].reshape(3,3)@basis
    shift=offset+1000*basis@d.xpos[j]-R@(offset+1000*basis@neutral.xpos[j])
    frame[a.body(j).name]=np.column_stack([R,shift]).tolist()+[[0,0,0,1]]
   frames.append(frame)
 y,h,x,z,g,b,f=np.array(data).T
 y=np.degrees(np.unwrap(np.radians(y)))
 dist=np.hypot(x,z)
 def travel(q):return abs(np.diff(q[::4])).sum()
 cost=dist[-1]/40+max(0,max(dist)-105)/10+max(0,max(g)-14)+max(0,max(h)-5)+max(0,-9-min(h))+max(0,max(f)-.38)*50
 scores=[travel(y)/30+np.ptp(y)/45-max(g)/4,travel(h)/13+travel(x)/70-max(g)/3,travel(np.clip(b,-10,10))/18+travel(y)/60]
 return np.array([*(np.array(scores)-cost),np.ptp(y),travel(y),np.ptp(h),travel(h),max(g),max(dist),dist[-1],max(f)])
def train(job):
 idx,k=job;v=variants[idx];a=build(v);rng=np.random.default_rng(984+k)
 mean=np.array([6,4,9,7,0,0,0,0,1,1,1,.1 if k!=2 else 1,0,0,0,0,0,0])
 sd=np.array([3]*4+[1.6]*4+[.7]*3+[.08 if k!=2 else .8]+[.22]*4+[.14]*2)
 best=-1e9
 for n in range(5):
  trials=mean+sd*rng.normal(size=(8,18))
  rewards=np.array([episode(a,v[2],p)[k] for p in trials])
  if rewards.max()>best:best=rewards.max();winner=trials[rewards.argmax()]
  # Gaussian policy gradient with centered rank advantages
  advantage=(rewards.argsort().argsort()-3.5)/2.3
  mean=mean+.85*np.mean((trials-mean)*advantage[:,None],axis=0)
  sd*=.86
 tests=[episode(a,v[2],winner,*case) for case in [(1,5,1),(.85,4.75,2),(1.15,5.05,0),(.93,5.05,2),(1.07,4.75,0)]]
 return [idx,k,*v,np.mean(tests[1:],axis=0)[k],min(t[k] for t in tests[1:]),*tests[0][3:],winner.tolist(),np.array(tests).tolist()]
if __name__=='__main__':
 print(build(variants[0]).body_pos,flush=True)
 with mp.get_context('spawn').Pool(6) as pool: rows=pool.map(train,itertools.product(range(27),range(3)),chunksize=1)
 json.dump(rows,open(out/'results.json','w'))
 with open(out/'ranking.csv','w') as file:
  w=csv.writer(file);w.writerow('id style pivot_aft_mm battery_forward_mm rear_mu mean_test worst_test yaw_span yaw_travel pitch_span pitch_travel gap_mm radius_mm end_mm peak_Nm'.split())
  for row in sorted(rows,key=lambda r:(r[1],-r[5])):w.writerow(row[:-2])
