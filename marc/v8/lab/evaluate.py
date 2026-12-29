from learn import *
data=[];out=[];moves=['Giggle','Fake-out','Twist'];seeds=[81,871,3031]
for k in range(3):
 sims=[run(k,mu,0) for mu in [.25,.5]]
 ps=[np.load(f'policy{k}_{seed}.npz')['best'] for seed in seeds]
 scores=[]
 for seed,p in zip(seeds,ps):
  for j,sim in enumerate(sims):
   stats=sim(p)[0]
   if not j:scores.append(stats[:,0])
   for name,row in zip(moves,stats):out.append([k,seed,[.25,.50][j],name,*np.round(row,5)])
 picks=np.argmax(scores,axis=0)
 p=np.array([ps[i][j] for j,i in enumerate(picks)])
 bank=[]
 for sim in sims:
  stats,q,qi,ids=sim(p)
  print(k,np.round(stats[:,[0,1,2,4,5,6,7]],2))
  clips=[]
  for n,r in enumerate(q):
   bars=[r[:,qi[ids[j%k]]] if k else np.zeros(N) for j in [0,1]]
   wheels=[r[:,qi[h]+i] for h in range(len(qi)) if h not in [0]+ids for i in [0,1]]
   frames=np.column_stack([r[:,:8],*bars,*wheels])[::5]
   clips.append(dict(seed=seeds[picks[n]],frames=frames.round(6).tolist(),stats=stats[n].round(5).tolist(),mean=float(np.mean(scores,axis=0)[n])))
  bank.append(clips)
 data.append(bank)
with open('results.csv','w') as f:
 w=csv.writer(f);w.writerow('rockers seed rear_mu task return pitch_span_deg yaw_span_deg neck_span_deg fore_aft_mm end_offset_mm gap_proxy_mm rocker_peak_Nm mean_drive_A peak_drive_A roll_abs_deg'.split());w.writerows(out)
Path('clips.json').write_text(json.dumps(data,separators=(',',':')))
