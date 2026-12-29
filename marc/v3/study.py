from layout import *
import csv,math,itertools
from math import sin,cos,radians,degrees,atan2,hypot
from pathlib import Path
D=Path(__file__).parent
masses=[(n,p,m,j) for n,p,d,m,c,j in items]+extra
def centre(a,yaw=0,batt=-9,head=0):
 t=radians(a);u=radians(yaw);M=X=Y=Z=0
 for n,(x,y,z),m,j in masses:
  if n=='3S pack max':y=batt
  if j=='head':x,y,z=x*cos(u)-y*sin(u),x*sin(u)+y*cos(u)-14+head,z+82
  if j in ['L','R']:y,z=y*cos(t)-z*sin(t),y*sin(t)+z*cos(t)
  M+=m;X+=x*m;Y+=y*m;Z+=z*m
 return M,X/M,-Y/M,Z/M
def check(a,yaw=0,head=0):
 m,x,f,z=centre(a,yaw,head=head);r=radians(a)
 gap=46*cos(r)-f;pitch=atan2(gap,z+46*sin(r))
 return [a,yaw,head,f,z,gap,degrees(pitch),111*sin(pitch+r),m*9.81*gap/2e6]
if __name__=='__main__':
 print(centre(0))
 with open(D/'balance.csv','w') as f:
  w=csv.writer(f);w.writerow('bar_deg yaw_deg head_back_shift_mm forwardCOMmm upCOMmm behindAxle_mm lean_deg rear_clearance_mm gravityMomentPerSideNm'.split())
  for h in [0,-15,-25]:
   for yaw in [0,25]:
    for a in range(0,76):
     row=check(a,yaw,h);w.writerow(row)
     if yaw==0 and a in [0,30,42,55,65]:print([round(v,2) for v in row])
 with open(D/'spacing.csv','w') as f:
  w=csv.writer(f);w.writerow(['A','B','axis separation mm at rest'])
  for (n,p,d,_,_,j),(o,q,e,_,_,k) in itertools.combinations(items,2):
   if (j=='head')!=(k=='head'):continue
   gap=max(abs(a-b)-(c+h)/2 for a,b,c,h in zip(p,q,d,e))
   if gap<1:print(n,o,gap)
   w.writerow([n,o,gap])
