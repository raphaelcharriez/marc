"""Saint-Venant warping, linear triangles, natural free edges, no stress allowables."""
import numpy as np,csv,math
def section(h,void=True):
 nx,ny=round(6/h),round(10/h)
 x,y=np.meshgrid(np.linspace(-3,3,nx+1),np.linspace(-5,5,ny+1))
 v=np.column_stack([x.ravel(),y.ravel()]);a=np.arange(len(v)).reshape(x.shape)[:-1,:-1].ravel()
 t=np.concatenate([np.stack([a,a+1,a+nx+2],1),np.stack([a,a+nx+2,a+nx+1],1)])
 if void:t=t[(abs(v[t].mean(1))>[1.5,3.5]).any(1)]
 r=v[t];cent=r.mean(1)
 # gradient of shape functions
 d=np.roll(r,-1,axis=1)-np.roll(r,1,axis=1)
 grad=np.stack([d[:,:,1],-d[:,:,0]],2)/h**2
 rot=np.column_stack([-cent[:,1],cent[:,0]])
 def GT(q):return np.bincount(t.ravel(),np.einsum('ijk,ik->ij',grad,q).ravel(),minlength=len(v))
 def G(w):return np.einsum('ijk,ij->ik',grad,w[t])
 w=np.zeros(len(v));res=-GT(rot);p=res.copy();rr=np.sum(res*res)
 for i in range(2000):
  u=GT(G(p));k=rr/(np.sum(p*u));w+=k*p;res-=k*u
  q=np.sum(res*res)
  if q<1e-14:break
  p=res+(q/rr)*p;rr=q
 assert q<1e-14
 # exact quadratic contribution of linear rigid twist within each triangle
 J=h*h*.5*(((G(w)+rot)**2).sum()+len(t)*h*h/9)
 return J
with open('section.csv','w') as f:
 w=csv.writer(f);w.writerow(['section','grid_mm','J_mm4','peak_deg','peak_differential_height_mm'])
 for void in [True,False]:
  for h in [.25,.125,.0625]:
   J=section(h,void);twist=.3645315*1000*137/(26000*J)
   w.writerow(['tube' if void else 'solid',h,J,math.degrees(twist),111*math.sin(twist)])
