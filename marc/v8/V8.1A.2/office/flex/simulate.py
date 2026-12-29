import numpy as np,csv,math
def section(h,end,core,skins=6):
 x,y=np.meshgrid(np.arange(-12,12+h/2,h),np.arange(-7,10+h/2,h))
 v=np.c_[x.ravel(),y.ravel()];a=np.arange(len(v)).reshape(x.shape)[:-1,:-1].ravel()
 t=np.vstack([np.c_[a,a+1,a+x.shape[1]+1],np.c_[a,a+x.shape[1]+1,a+x.shape[1]]])
 X,Y=v[t].mean(1).T
 if end:
  # 1.7 mm half-chord removed for final 1.7 mm of span
  mask=((Y>=4.65)|((abs(X)<3)&(Y>=-4.75))) & ((abs(abs(X)-8)>=1.7) if end==2 else True)
  t=t[mask]; X,Y=X[mask],Y[mask]
 # assume dense ends, .42 line width x5, .16 layers x6
 g=np.ones(len(t)) if end else np.where((abs(X)<9.9)&(abs(Y-1.5)<8.5-.16*skins),core,1.)
 I=(g*((Y-np.average(Y,weights=g))**2+h*h/18)).sum()*h*h/2
 r=v[t];d=np.roll(r,-1,axis=1)-np.roll(r,1,axis=1)
 grad=np.stack([d[:,:,1],-d[:,:,0]],2)/h**2
 rot=np.c_[-Y,X]
 def GT(q):return np.bincount(t.ravel(),np.einsum('ijk,ik->ij',grad,q*g[:,None]).ravel(),minlength=len(v))
 def G(w):return np.einsum('ijk,ij->ik',grad,w[t])
 w=np.zeros(len(v));res=-GT(rot);p=res.copy();rr=sum(res**2)
 for i in range(3000):
  u=GT(G(p));k=rr/np.sum(p*u);w+=k*p;res-=k*u
  q=np.sum(res**2)
  if q<1e-12:break
  p=res+(q/rr)*p;rr=q
 assert q<1e-12
 J=h*h*.5*np.sum(g*(((G(w)+rot)**2).sum(1)+h*h/9))
 return J,I,g.sum()*h*h/2
def read(name):return list(csv.DictReader(open(name+'.csv')))
runs=read('replay')
mass=(sum(float(r['grams']) for r in read('mass-study') if r['item']!='Tie')+49.85*1.22)/1000
peak=max(float(r['torque_Nm']) for r in runs)
print('kg',mass,'peak',peak)
f=open('results.csv','w');out=csv.writer(f)
out.writerow('mesh_mm case E_MPa G_MPa core_ratio bend1g_mm bend3g_mm neutral_deg peak_deg overload_deg end_fraction count_over_0.5 G_required_MPa'.split())
for h in [.5,.25]:
 ends=[section(h,i,1) for i in [1,2]]
 for name,E,G,c in [('soft',2200,450,.1),('middle',3200,900,.25),('skins12',3200,900,.25),('solidSame',3200,900,1),('dense',3950,1400,1)]:
  sect=np.array([section(h,0,c,12 if name=='skins12' else 6)]+ends)
  J,I,A=sect.T
  L=np.array([55.8,4.7,1.7])
  compliance=2*L/J
  perNm=math.degrees(1000*compliance.sum()/G)
  bend=mass*9.81/2*(np.sum(-np.diff([62.2**3,6.4**3,1.7**3,0])/(3*E*I))+np.sum(L/(.8*G*A)))
  row=[h,name,E,G,c,bend,3*bend,.11648*perNm,peak*perNm,2.5*peak*perNm,1-compliance[0]/compliance.sum(),sum(float(r['torque_Nm'])*perNm>.5 for r in runs),G*peak*perNm/.5]
  out.writerow(row);print(name,np.round(row[5:],4))
  if h==.25:
   for r in runs:r[name+'_deg']=float(r['torque_Nm'])*perNm
with open('motions.csv','w') as m:
 w=csv.DictWriter(m,fieldnames=runs[0]);w.writeheader();w.writerows(runs)
