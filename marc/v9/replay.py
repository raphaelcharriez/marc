from pathlib import Path
import os,sys,csv,tempfile,json
import numpy as np
D=Path(__file__).resolve().parent
W=D.parent/'v8/lab/wild'
sys.path.insert(0,str(W))
from search import metrics
from physics import run
p=np.load(W/'bank.npz')['p']
ref={(int(r['id']),float(r['mu'])):r for r in csv.DictReader(open(W/'archive.csv'))}
names=dict(zip([568,529,633,538,599,52],['The crab walk','Popcorn','Hard no','Boomerang','Double take','The getaway']))
rows=[];traces={}
with tempfile.TemporaryDirectory() as tmp:
 os.chdir(tmp)
 for extra,scale in [(0,1),(50,1),(0,.85)]:
  mass=list(csv.reader(open(W/'mass.csv')))
  mass[2][1]=str(int(mass[2][1])+extra)
  with open('mass.csv','w') as f:csv.writer(f).writerows(mass)
  for mu in [.25,.5]:
   sim=run(1,mu,wheel_scale=scale)
   for i in range(0,len(p),48):
    q,A=sim(p[i:i+48])
    F,_,_,ok=metrics(A)
    for j,a in enumerate(A):
     k=i+j;s=a[:,7];idx=s.argmax()
     if not extra and scale==1:
      r=ref[k,mu]
      assert abs(float(r['torque_Nm'])-max(s))<1e-6 and ok[j]==(r['pass']=='True')
      traces[f'{k}-{mu}']=np.column_stack([s,np.degrees(a[:,3])])[::3].round(5).tolist()
     rows.append([k,names.get(k,''),mu,extra,int(ok[j]),*np.round([s[idx],np.sqrt(np.mean(s*s)),idx*.004,np.degrees(F[j,2]),F[j,0]*1000,F[j,11],s[idx]*1000/6.55/4,s[idx]*1000/6.55],6),scale])
   print(extra,mu,flush=True)
 os.chdir(D)
with open(D/'Replay.csv','w') as f:
 w=csv.writer(f,lineterminator='\n')
 w.writerow('id name friction extra_head_g screen peak_Nm rms_Nm peak_s pitch_travel_deg path_mm motor_rms_A four_lugs_N_each one_lug_N wheel_scale'.split())
 w.writerows(rows)
(D/'Studio.html').write_text((D/'template.html').read_text().replace('DATA_HERE',json.dumps(rows,separators=(',',':'))).replace('TRACE_HERE',json.dumps(traces,separators=(',',':'))))
