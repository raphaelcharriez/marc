import sys
sys.path.insert(0,'..')
from giggle import gesture
exec(open('drive.py').read().split("with open('drive.csv'")[0])
m=make(46,21,shift=20);d=mj.MjData(m);bias=0
for i in range(500):
 d.ctrl[2:]=bias;mj.mj_step(m,d);bias-=.012*d.qpos[7]
rows=[]
for i in range(1001):
 t=i*.002
 d.ctrl[2:]=bias-radians(gesture(t)[0]);mj.mj_step(m,d)
 contacts={m.geom_bodyid[g] for c in d.contact for g in c.geom}
 rows.append([t,degrees(2*asin(d.qpos[5])),max(abs(d.actuator_force[2:])),int({3,4,6,7}.issubset(contacts))])
np.savetxt('giggle.csv',rows,delimiter=',',header='seconds,pitch_deg,peak_side_Nm,all_wheels',fmt='%.6f')
print(np.min(rows,axis=0),np.max(rows,axis=0))
