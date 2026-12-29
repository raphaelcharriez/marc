from physics import *
def metrics(A):
 X,Y,Yaw,P,H,R,G,S,I,J=A.transpose(2,0,1)
 span=lambda a:np.ptp(a,1)
 peak=lambda a:abs(a).max(1)
 travel=lambda a:abs(np.diff(a[:,::5],axis=1)).sum(1)
 path=np.hypot(np.diff(X,axis=1),np.diff(Y,axis=1)).sum(1)
 twist=travel(Yaw);bob=travel(P);look=travel(H)
 rms=np.maximum((I**2).mean(1),(J**2).mean(1))**.5
 radius=peak(np.hypot(X,Y));end=np.hypot(X[:,-1],Y[:,-1])
 ok=(radius<.174)&(peak(P)<.14)&(peak(H)<.442)&(peak(R)<.025)&(peak(G)<.0007)&(peak(S)<.38)&(rms<.168)&(peak(Yaw)<1.95)
 feats=np.column_stack([path,twist,bob,look,end,span(Yaw),span(P),span(H),radius,peak(G),peak(S),rms,span(X),span(Y),Yaw[:,-1]])
 # total variation bins, net displacement, relative neck and steering direction
 keys=np.column_stack([np.digitize(f,edges) for f,edges in [(path,[.08,.16,.25,.34]),(twist,[.6,1.3,2.2,3.1]),(bob,[.32,.6,.9,1.22]),(look,[1.25,2.5,3.6,4.7]),(end,[.035,.10]),((np.diff(Yaw,axis=1)*np.diff(H,axis=1)).sum(1),[0])]])
 quality=span(Yaw)+span(P)*6+span(H)+path*4-2*rms-peak(S)-end*2-abs(Yaw[:,-1])*.22
 return feats,keys,quality,ok
if __name__=='__main__':
 rng=np.random.default_rng(804)
 sim=run(1,.25,0);archive={};n=0
 for g in range(80):
  p=rng.normal(size=(64,57))*rng.uniform(.4,2.1,(64,1));p[:,-1]=rng.uniform(.065,.31,64)
  if archive:
   bank=list(archive.values())
   for i in range(52):
    a,b=[bank[j][1] for j in rng.integers(len(bank),size=2)]
    p[i]=a.copy();idx=rng.integers(0,4)
    if i%3==0:p[i,idx:56:4]=b[idx:56:4]
    p[i,:56]+=rng.normal(0,rng.uniform(.12,.75),56)
    p[i,-1]=np.clip(a[-1]+rng.normal(0,.031),.06,.34)
  _,A=sim(p);F,K,Q,V=metrics(A);n+=sum(V)
  for i in np.where(V)[0]:
   key=tuple(K[i])
   if key not in archive or archive[key][0]<Q[i]:archive[key]=(Q[i],p[i].copy(),g)
  if g%10==9:print(g,n,len(archive),flush=True)
 np.savez('bank.npz',p=[v[1] for v in archive.values()],cell=list(archive),generation=[v[2] for v in archive.values()])
