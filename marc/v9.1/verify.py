from discover import *
p=np.load('bank.npz')['p']
sim=run(1,.5)
m=build(1,.5);d=mj.MjData(m)
q,A=sim(p[[54,140,284]])
for row,f in zip(q,measure(q,A)):
 gaps=[]
 for a in row:
  d.qpos[:]=a;mj.mj_forward(m,d)
  gaps.append([d.body('w'+k).xpos[2]-.034 for k in ['00','01','10','11']])
 assert abs(np.max(gaps)-f[9])<1e-8
 print(np.max(gaps,axis=0))
