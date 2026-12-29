"""Offline only. No serial port or motion output."""
import xml.etree.ElementTree as ET
import mujoco as mj
from bench import *
floor=np.loadtxt(ROOT/'sweep.csv',delimiter=',',skiprows=1,usecols=(0,1))
def model(k,damping):
    tree=ET.parse(ROOT/'stock.xml')
    b=tree.find('.//body[@name="body"]')
    for side,sign in [('L',1),('R',-1)]:
        bar=b.find(f"body[@name='{side}bar']")
        b.remove(bar)
        car=ET.SubElement(b,'body',name=side+'slide',pos=bar.get('pos'))
        ET.SubElement(car,'joint',name=side+'spring',type='slide',axis='0 0 1',limited='true',range='-.0022 .0022',stiffness=str(k),damping=str(damping),springref=str(-.6709*9.81/(2*k)),solreflimit='.005 1')
        servo=next(g for g in b.findall('geom') if g.get('mass')=='0.055' and sign*float(g.get('pos').split()[1])>0)
        b.remove(servo);servo.set('pos',f'-.01 {sign*.041} 0');car.append(servo)
        bar.set('pos','0 0 0');car.append(bar)
    return mj.MjModel.from_xml_string(ET.tostring(tree.getroot(),encoding='unicode'))
def rollout(m,profile,p,mu=.25,frames=None,scale=1):
    d=mj.MjData(m);mj.mj_forward(m,d)
    names=['body']+[s+n for s in 'LR' for n in ['slide','bar','front','rear']]
    ids={n:m.body(n).id for n in names}
    for s in 'LR':m.geom_friction[m.body_geomadr[ids[s+'rear']],0]=mu
    wheel=[m.joint(s+'drive').dofadr[0] for s in 'LR']
    joints=[m.joint(s+'raise').qposadr[0] for s in 'LR']
    slides=[m.joint(s+'spring').qposadr[0] for s in 'LR']
    axles=[ids[s+n] for s in 'LR' for n in ['front','rear']]
    neutral=d.xpos.copy();bias=.019
    for _ in range(100):
        d.ctrl[2:]=bias;mj.mj_step(m,d,nstep=5);bias-=.055*d.qpos[joints[0]]
    t=np.arange(160)*.02
    env=np.clip(np.minimum(t/.24,(2.8-t)/.38),0,1)
    f,r,a,b,c,e,h,l=p
    common=env*a*np.sin(f*t);turn=env*b*np.sin(r*t+c)
    nod=env*e*np.sin(l*t+c);lean=env*h*np.cos(r*t)
    refs=np.array([common-turn,common+turn,nod+lean,nod-lean])
    for j,key in enumerate(['wheel','wheel','rocker','rocker']):
        refs[j]=scale*predict(t,np.clip(refs[j],-14 if j<2 else -12,14 if j<2 else 12),profile[key]['params'])
    start=d.qpos[:2].copy();log=[]
    for i in range(len(t)):
        d.ctrl[:2]=np.clip(.018*(refs[:2,i]*np.pi/30-d.qvel[wheel]),-.052,.052)
        d.ctrl[2:]=bias+refs[2:,i]*2*np.pi/4096
        mj.mj_step(m,d,nstep=10)
        yaw=np.degrees(np.arctan2(d.xmat[1,3],d.xmat[1,0]))
        pitch=np.degrees(np.arcsin(-d.xmat[1,6]))
        clearance=np.interp(pitch,floor[:,0],floor[:,1])+1000*(d.xpos[1,2]-.021*d.xmat[1,6]) -34-67*abs(d.xmat[1,7])
        log.append([yaw,pitch,*((d.qpos[:2]-start)*1000),max(abs(d.qpos[slides]))*1000,max(d.xpos[axles,2])*1000-34,clearance,max(abs(d.actuator_force[2:])),*np.degrees(d.qpos[joints])])
        if frames is not None and i%2==0:
            frame={};basis=np.diag([-1.,-1.,1.]);origin=np.array([7.,0.,-34.])
            for n,j in ids.items():
                R=basis@d.xmat[j].reshape(3,3)@basis
                shift=origin+1000*basis@d.xpos[j]-R@(origin+1000*basis@neutral[j])
                frame[n]=np.column_stack([R,shift]).tolist()+[[0,0,0,1]]
            frames.append(frame)
    y,h,x,z,slide,gap,clear,force,left,right=np.array(log).T
    radius=np.hypot(x,z)
    valid=max(slide)<2 and min(clear)>3 and max(force)<.38 and max(gap)<6 and max(abs(left))<4 and max(abs(right))<4
    travel=lambda a:np.sum(np.abs(np.diff(a[::3])))
    metrics=[np.ptp(y),travel(y),np.ptp(h),travel(h),max(radius),radius[-1],max(slide),max(0,max(gap)),min(clear)]
    return [bool(valid),*map(float,metrics)]
def main(folder,scale):
    p=analyze(folder)
    (folder/'profile.json').write_text(json.dumps(p,indent=2))
    if scale!=1:
        folder=folder/"stretch";folder.mkdir(exist_ok=True)
    rng=np.random.default_rng(232)
    models=[model(p['spring']['k'],c) for c in [6,2,12]]
    trials=[]
    for j in range(240):
        params=rng.uniform([2,1.7,0,0,0,0,0,2],[9,7,14,14,6.28,12,10,13])
        trials.append((params,rollout(models[0],p,params,scale=scale)))
    good=[(i,m) for i,(_,m) in enumerate(trials) if m[0]]
    labels=['Swivel','Sneak','Chuckle']
    scores=[lambda m:m[1]+.35*m[2]-.5*m[5],lambda m:m[5]-m[6]-.35*m[1],lambda m:m[4]-m[1]-.4*m[5]]
    frames=[];chosen={}
    for name,score in zip(labels,scores):
        for idx,m in sorted(good,key=lambda z:score(z[1]),reverse=True):
            if idx in [v['id'] for v in chosen.values()]:continue
            params=trials[idx][0]
            checks=[rollout(mod,p,params,mu,scale=scale) for mod in models for mu in (.15,.25,.4)]
            if all(r[0] for r in checks):
                chosen[name]=dict(id=idx,nominal=m,checks=checks)
                rollout(models[0],p,params,frames=frames,scale=scale)
                print(name,idx,np.round(m,2));break
        else:raise ValueError('No robust candidate for '+name)
    with (folder/'search.csv').open('w') as f:
        w=csv.writer(f);w.writerow('id valid yaw_span yaw_travel pitch_span pitch_travel radius_mm end_mm stroke_mm gap_mm floor_mm f r a b c e h l'.split())
        for i,(params,m) in enumerate(trials):w.writerow([i,*m,*params])
    (folder/'winners.json').write_text(json.dumps(dict(origin=p['origin'],passed=len(good),moves=chosen),indent=2))
    (folder/'poses.json').write_text(json.dumps(frames))
    print(len(good),'passed in nominal conditions')
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('source',choices=['demo','hardware'])
    ap.add_argument("--stretch",action="store_true")
    args=ap.parse_args();main(ROOT/args.source,3 if args.stretch else 1)
