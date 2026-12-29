import numpy as np,csv,math
def section(h,end,core,skins=6):
 x,y=np.meshgrid(np.arange(-R,R+h/2,h),np.arange(10-D,10+h/2,h))
 v=np.c_[x.ravel(),y.ravel()];a=np.arange(len(v)).reshape(x.shape)[:-1,:-1].ravel()
 t=np.vstack([np.c_[a,a+1,a+x.shape[1]+1],np.c_[a,a+x.shape[1]+1,a+x.shape[1]]])
 X,Y=v[t].mean(1).T
 if end:
  # 1.7 mm half-chord removed for final 1.7 mm of span
  mask=((Y>=4.65)|((abs(X)<K)&(Y>=(-4.75 if K==3 else -6.5)))|((abs(X)>12.5)&(Y>=-7))) & ((abs(abs(X)-8)>=1.7) if end==2 else True)
 else:mask=abs(X)<W
 t=t[mask]; X,Y=X[mask],Y[mask]
 # assume dense ends, .42 line width x5, .16 layers x6
 g=np.ones(len(t)) if end else np.where((abs(X)<W-2.1)&(abs(Y-(10-D/2))<D/2-.16*skins),core,1.)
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
def calc(h,width,depth,key,skin=12,E=3200,G=900,c=.25,rib=15.5):
 global W,D,K,R
 W,D,K,R=width/2,depth,key/2,rib
 J,I,A=np.array([section(h,i,c,skin) for i in range(3)]).T
 comp=2*np.array([55.8,4.7,1.7])/J
 return np.degrees(comp.sum()*364.5315/G),comp[1:].sum()/comp.sum()
if __name__=='__main__':
 runs=list(csv.DictReader(open('replay.csv')))
 peak=max(float(r['torque_Nm']) for r in runs)
 with open('comparison.csv','w') as f:
  w=csv.writer(f);w.writerow('case mesh_mm depth key skins G_MPa core_ratio peak_deg end_fraction count_over_025'.split())
  for name,d,k,s,G,c,r in [('original',17,6,6,900,.25,12),('12skins',17,6,12,900,.25,12),('ribsOnly',17,6,12,900,.25,15.5),('wideOnly',17,10,12,900,.25,12),('combined',17,10,12,900,.25,15.5),('final',18,10,12,900,.25,15.5),('soft',18,10,12,450,.1,15.5),('dense',18,10,12,900,1,15.5)]:
   for h in ([.5,.25,.2] if name=='final' else [.25]):
    angle,frac=calc(h,24,d,k,s,G=G,c=c,rib=r)
    for row in runs:row[name+'_deg']=angle*float(row['torque_Nm'])/peak
    w.writerow([name,h,d,k,s,G,c,angle,frac,sum(row[name+'_deg']>.25 for row in runs)])
 with open('motions.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=runs[0]);w.writeheader();w.writerows(runs)
