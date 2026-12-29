from record import *
import numpy as np
def check(ok,msg):
    if not ok:raise ValueError(msg)
def read(folder,origin):
    m=json.loads((folder/'meta.json').read_text())
    raw=(folder/'trace.csv').read_bytes()
    check(m['origin']==origin and m['fixture']=='P2-lockout','Wrong source or fixture')
    check(m['sha256']==hashlib.sha256(raw).hexdigest(),'Trace integrity failure')
    name=m['move']
    rows=list(csv.DictReader(io.StringIO(raw.decode())))
    def col(k):return np.array([float(r[k]) for r in rows])
    t=col('seconds');u=col('target_rpm');y=col('measured_rpm');c=col('encoder');d=col('duty')
    end=marc.MOVES[name][-1][0]
    check(len(t)>20 and t[0]<.01 and end-.001<=t[-1]<=end+.16 and np.all((np.diff(t)>0)&(np.diff(t)<=.16)),'Incomplete or bad timestamps')
    check(np.isfinite([t,u,y,c,d]).all() and abs(y).max()<=40 and abs(d).max()<=.38,'Telemetry range')
    expected=np.array([marc.pose(name,x) for x in t])
    check(abs(expected[:,0]-u).max()<=1,'Wheel command mismatch')
    if name!='nod':
        check(np.ptp(c)>15 and np.sum(u*y)>0,'Missing or reversed encoder')
        check(np.mean(abs(np.diff(c)*60/2527.08/np.diff(t)-y[1:]))<5,'Encoder / rpm disagreement')
    a=h=np.zeros_like(t)
    if name!='wheel':
        a=col('target_ticks')-m['center'];h=col('actual_ticks')-m['center']
        check(abs(a-expected[:,1]).max()<=1 and abs(h).max()<=21 and np.ptp(h)>=6 and abs(h[-1])<=4,'Servo trace inconsistent')
        check(np.all((col('volts')>=9)&(col('volts')<=12.6)&(col('temp_C')<50)),'Invalid servo telemetry')
    return name,t,u,y,a,h,dict(run=folder.name,move=name,net_turns=float((c[-1]-c[0])/2527.08),
        peak_rpm=float(max(abs(y))),peak_duty=float(max(abs(d))),rpm_mae=float(np.mean(abs(y-u))),
        pitch_target_error_deg=float(np.mean(abs(a-h))*360/4096),sample_gap_ms=float(max(np.diff(t))*1000))
def predict(t,u,p):
    # Exact first-order response to zero-order-held commands with transport delay
    g,tau,lag=p
    x=np.zeros(len(t))
    j=0;cmd=0.
    for i in range(1,len(t)):
        cur=t[i-1];v=x[i-1]
        while j<len(t) and t[j]+lag<=t[i]:
            dt=t[j]+lag-cur
            v+=(g*cmd-v)*(1-np.exp(-dt/tau))
            cur=t[j]+lag;cmd=u[j];j+=1
        x[i]=v+(g*cmd-v)*(1-np.exp(-(t[i]-cur)/tau))
    return x
def fit(trials):
    best=(float('inf'),None)
    for lag in np.arange(0,.151,.01):
        for tau in np.geomspace(.015,.45,45):
            x=np.concatenate([predict(t,u,[1,tau,lag]) for t,u,y in trials])
            y=np.concatenate([y for t,u,y in trials])
            g=float(x@y/(x@x))
            err=float(np.sqrt(np.mean((x*g-y)**2)))
            if err<best[0]:best=(err,[g,float(tau),float(lag)])
    check(best[1] and .4<best[1][0]<1.6,'Unusable fit gain')
    return best
def spring(path):
    rows=list(csv.DictReader(path.open()))
    if not rows:return dict(k=1040.,source='catalog pair, assumed')
    vals=[]
    for direction in ('load','unload'):
        v=np.array([[float(r[k]) for k in ('total_supported_g','front_gap_mm','rear_gap_mm')] for r in rows if r['direction']==direction])
        check(len(v)>=4 and np.isfinite(v).all() and min(v[:,0])>0 and np.ptp(v[:,0])>=100,'Need four distinct loads each way spanning 100 g')
        check(np.all(np.diff(v[:,0])*(1 if direction=='load' else -1)>0),'Load order')
        check(v[:,1:].min()>15.6 and v[:,1:].max()<19.6 and max(abs(v[:,1]-v[:,2]))<.5,'Stop contact or binding')
        x=-v[:,1:].mean(axis=1);y=v[:,0]*.00981
        check(np.corrcoef(x,y)[0,1]>.97,'Nonlinear spring response')
        vals.append(float(np.polyfit(x,y,1)[0]*1000))
    check(max(vals)/min(vals)<1.25 and 400<min(vals) and max(vals)<2000,'Check hysteresis or units')
    return dict(k=sum(vals)/2,source='gap test',load_unload_N_m=vals)
def analyze(folder):
    demo=folder.name=='demo'
    origin='synthetic' if demo else 'bench'
    data=[read(p.parent,origin) for p in sorted(folder.glob('*/meta.json'))]
    counts={n:sum(r[0]==n for r in data) for n in marc.MOVES}
    check(min(counts.values())>=(1 if demo else 3),f'Incomplete trials {counts}. No fit produced.')
    result=dict(origin=origin,counts=counts,spring=spring(folder/'spring.csv'),runs=[r[-1] for r in data])
    for key,name,index,limit in [('wheel','wheel',2,4),('rocker','nod',4,5)]:
        trials=[(r[1],r[index],r[index+1]) for r in data if r[0]==name]
        err,p=fit(trials)
        test={r[-1]['run']:float(np.sqrt(np.mean((predict(r[1],r[index],p)-r[index+1])**2))) for r in data if r[0] in ('peek','giggle')}
        result[key]=dict(params=p,train_rmse=err,validation_rmse=test)
        check(max(err,max(test.values()))<=limit,f'{key} model error {err}, {test} exceeds {limit}')
    return result
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('source',choices=['demo','hardware'])
    args=ap.parse_args()
    base=ROOT/args.source
    profile=analyze(base)
    print(profile['origin'],profile['counts'],profile['spring'])
    for key in ('wheel','rocker'):print(key,profile[key])
    (base/'profile.json').write_text(json.dumps(profile,indent=2))
