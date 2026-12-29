from evolve import *
out=Path('springs')
rates=list(itertools.product([450,850,1500],[2,6,12]))
xml=(out/'stock.xml')
if __name__=='__main__':mj.mj_saveLastXML(str(xml),build(variants[13]))
floor=np.loadtxt('sweep.csv',delimiter=',',skiprows=1,usecols=(0,1))
def model(i):
 if i==-1:return mj.MjModel.from_xml_path(str(xml))
 k,c=rates[i];tree=ET.parse(xml)
 for s in 'LR':
  body=tree.find(f".//body[@name='{s}bar']")
  body.insert(0,ET.Element('joint',name=s+'spring',type='slide',axis='0 0 1',limited='true',range='-.004 .004',stiffness=str(k),damping=str(c),springref=str(-.7809*9.81/(2*k)),solreflimit='.005 1'))
 return mj.MjModel.from_xml_string(ET.tostring(tree.getroot(),encoding='unicode'))

def episode(a,mu,p,scale=1,V=5,delay=1,frames=None,custom=None):
 for j in (4,7):a.geom_friction[a.body_geomadr[j],0]=mu*scale
 wheel=[a.joint(s+"drive").dofadr[0] for s in "LR"]
 hinge=a.joint("Lraise").qposadr[0]
 sliders=[a.joint(s+"spring").qposadr[0] for s in "LR"] if a.nq>13 else []
 d=mj.MjData(a);bias=.019
 for i in range(120):
  d.ctrl[2:]=bias;mj.mj_step(a,d,nstep=5);bias-=.055*d.qpos[hinge]
 neutral=mj.MjData(a);mj.mj_forward(a,neutral)
 basis=np.diag([-1.,-1.,1.]);offset=np.array([7.,0.,-34.])
 start=d.qpos[:2].copy()
 hist=[[0,0,bias,bias]]*delay;data=[]
 T=np.arange(160)*.02
 wave=np.stack([np.interp(T,np.linspace(0,2.85,9),np.tanh(q)) for q in p[:36].reshape(4,9)],axis=1)
 if custom is not None:wave=custom
 for i,t in enumerate(T):
  env=max(0,min(1,t*6,(2.85-t)*3))
  speed,turn,tilt,twist=wave[i]*env*[.20,2.3,5,4]
  turn-=p[36]*d.qvel[5];speed-=p[37]*d.qvel[0]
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
  left,right=1000*d.qpos[sliders] if sliders else (0.,0.)
  pivot=1000*(d.xpos[1,2]-.021*d.xmat[1,6])-34
  clear=np.interp(pitch,floor[:,0],floor[:,1])+pivot-67*abs(d.xmat[1,7])
  data.append([yaw,pitch,*((d.qpos[:2]-start)*1000),max(gap),gap[0]+gap[3]-gap[1]-gap[2],max(abs(d.actuator_force[2:])),left,right,pivot,clear])
  if frames is not None and i%2==0:
   frame={}
   for j in range(1,8):
    R=basis@d.xmat[j].reshape(3,3)@basis
    shift=offset+1000*basis@d.xpos[j]-R@(offset+1000*basis@neutral.xpos[j])
    frame[a.body(j).name]=np.column_stack([R,shift]).tolist()+[[0,0,0,1]]
   frames.append(frame)
 y,h,x,z,g,b,f,l,r,piv,clear=np.array(data).T
 y=np.degrees(np.unwrap(np.radians(y)))
 dist=np.hypot(x,z)
 desc=np.array([y/90,h/6,x/110,z/110,b/10,(l+r)/4,(l-r)/5])[:,7::8].flatten()
 travel=max(max(abs(l)),max(abs(r)))
 valid=travel<3.95 and min(clear)>3 and max(dist)<155 and min(h)>-9 and max(h)<5 and max(g)<14 and max(f)<.42
 return desc,[bool(valid),np.ptp(y),np.ptp(h),max(g),max(dist),dist[-1],max(f),x[-1],z[-1],y[-1],travel,np.ptp((l+r)/2),np.ptp(l-r),min(clear),np.ptp(piv)]
models={}
def trial(pair):
 i,p=pair
 if i not in models:models[i]=model(i)
 return episode(models[i],.25,p)
if __name__=='__main__':
 rng=np.random.default_rng(419)
 archive=[];bank=[]
 def fresh():
  return np.r_[rng.normal(0,1.3,36),rng.normal(0,.15,2)]
 with mp.get_context('spawn').Pool(6) as pool:
  for gen in range(18):
   jobs=[]
   for j in range(54):
    if not archive or rng.random()<.15:
     jobs.append((j%9,fresh()));continue
    i,p,*_=archive[rng.integers(len(archive))]
    child=p.copy();axis=rng.integers(4)
    child[9*axis:9*axis+9]+=rng.normal(0,1,9)
    child+=fresh()*.15
    jobs.append((i if rng.random()<.7 else int(rng.integers(9)),child))
   results=pool.map(trial,jobs)
   pop=[(*job,d,m) for job,(d,m) in zip(jobs,results) if m[0]]
   if len(pop)<8:continue
   X=np.array([r[2] for r in pop+archive])
   D=np.linalg.norm(X[:len(pop),None]-X[None,:],axis=2)
   score=np.sort(D,axis=1)[:,1:9].mean(axis=1)
   archive.extend(pop[j] for j in np.argsort(score)[-8:])
   bank.extend(pop)
   print(gen,len(pop),len(archive),flush=True)
 def save(name,rows):
  json.dump([[i,p.tolist(),d.tolist(),m] for i,p,d,m in rows],open(out/name,'w'))
 save('archive.json',archive)
 save('bank.json',bank)
