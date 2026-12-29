from search import *
bank=np.load('bank.npz');p=bank['p'];out=[]
with open('archive.csv','w') as f:
 w=csv.writer(f);w.writerow('id generation mu pass path_m yaw_travel_rad pitch_travel_rad neck_travel_rad end_m yaw_span_rad pitch_span_rad neck_span_rad radius_m lift_proxy_m torque_Nm motor_rms_A x_span_m y_span_m end_yaw_rad'.split())
 for mu in [.25,.5]:
  sim=run(1,mu,0);arr=[];tr=[]
  for start in range(0,len(p),48):
   q,A=sim(p[start:start+48]);F,K,Q,V=metrics(A)
   for j,a in enumerate(F):w.writerow([start+j,bank['generation'][start+j],mu,V[j],*a.round(7)])
   arr.append(np.column_stack([F,V]))
   tr.append(q[:,::5,:])
  out.append((np.concatenate(arr),np.concatenate(tr)))
a,b=[o[0] for o in out]; q=np.stack([o[1] for o in out])
print('pass',a[:,-1].sum(),b[:,-1].sum())
np.savez('eval.npz',a=a,b=b,q=q)
