import numpy as np
d=np.load('eval.npz');a,b,q=[d[n] for n in ['a','b','q']]
ok=(a[:,-1]*b[:,-1])>0
def show(i):
 x=a[i];print(i,*np.round(np.r_[x[0:5]*[1000,57,57,57,1000],x[5:8]*57,x[12:]*[1000,1000,57,1],b[i,[4,5]]*[1000,57]]).astype(int))
if __name__=='__main__':
 for f in [a[:,2],a[:,5],a[:,13],a[:,0]-a[:,4]*2,a[:,3]-a[:,0]*10,a[:,1]-a[:,5],a[:,4]-b[:,4],a[:,5]-b[:,5],a[:,6]-a[:,0]*.5-a[:,1]*.1]:
  for i in np.argsort(-f*ok)[:2]:show(i)
