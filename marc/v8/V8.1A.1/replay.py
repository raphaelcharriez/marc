from dynamics import *
bank=np.load('../lab/wild/bank.npz')['p']
ids=[c['id'] for c in json.loads(Path('../lab/wild/clips.json').read_text())]
with open('replay.csv','w') as f:
 w=csv.writer(f);w.writerow('id mu torque_Nm max_pitch_deg lift_proxy_mm drive_RMS_A pitch_screen all_screens'.split())
 verdict=np.ones(len(ids),bool);torque=[]
 for mu in [.25,.5]:
  sim=run(1,mu,0)
  A=np.concatenate([sim(bank[ids[i:i+40]])[1] for i in range(0,len(ids),40)])
  X,Y,yaw,P,H,R,G,S,I,J=A.transpose(2,0,1)
  peak=lambda r:abs(r).max(1)
  rms=np.sqrt(np.maximum((I**2).mean(1),(J**2).mean(1)))
  ok=(peak(np.hypot(X,Y))<.174)&(peak(P)<.14)&(peak(H)<.442)&(peak(R)<.025)&(peak(G)<.0007)&(peak(S)<.38)&(rms<.168)&(peak(yaw)<1.95)
  torque.extend(peak(S));verdict &= ok
  for row in zip(ids,[mu]*len(ids),peak(S),np.degrees(peak(P)),peak(G)*1000,rms,peak(S)<.38,ok):w.writerow(row)
print('passing both',verdict.sum(),'torque',np.percentile(torque,[50,95,100]))
