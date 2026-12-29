from cycle import *
def score(l,con):
 t=l[:,0];hold=(t>=1.45)&(t<=1.99)
 if not hold.any():return [False]+[999]*10
 err=max(abs(l[hold,2]-con[0][1]))*57.296
 gap=l[hold,8:10].min()*1000
 travel=max(abs(l[:,7]-l[0,7]))*1000
 rpm=max(l[:,10])*9.5493
 fault=l[-1,13]
 land=abs(l[-1,8:10]).max()*1000
 fall=np.diff(l[:,8])/.004
 hit=max([0]+[-v for v,y,u in zip(fall,l[1:,8],t[1:]) if u>2 and y<.001])
 speed=max(l[:,12])*57.296
 torque=max(l[:,11])
 ok=len(l)==975 and not fault and err<3 and gap>38 and travel<100 and rpm<100 and land<.5 and abs(l[-1,4])<.01 and max(l[:,16:18].flat)<.001 and speed<255 and abs(l[-1,2])<.025
 return [bool(ok),err,gap,travel,rpm,fault,land,hit,speed,torque,l[:,2].max()*57.296]
if __name__=='__main__':
 m=make(28,21);con=linear(m,radians(30))
 for b in [.03,.05,.07,.09,.11,.13]:
  for dur in [.3,.45,.6]:
   l=cycle(m,con,brake=b,down=dur)
   print(b,dur,np.round(score(l,con),3))
