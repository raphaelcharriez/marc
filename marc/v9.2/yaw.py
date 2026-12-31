from model import *
with open('Yaw.csv','w') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['pitch','yaw','part','tire','overlap'])
 for p in range(-12,13,2):
  for y in range(-26,27,2):
   for k in ['20_bezel','22_frame','23_back']:
    a=turn(g[k].translate((2,0,0)).rotate((0,0,y)).translate((-2,0,0)),p)
    for side in ['L tire','R tire']:
     v=abs((a^g[side]).volume())
     if v>.01:w.writerow([p,y,k,side,round(v,3)])
