from design import *
for n,a in hardware.items():
 if 'nyloc' in n:continue
 x,y,z,u,v,w=a.bounding_box()
 if n.startswith('neck'):driver=C((x+u)/2,(y+v)/2,1.8,z-65,z)
 elif n.startswith(('face','bridge','rear')):driver=X((y+v)/2,(z+w)/2,1.9,u,u+90)
 elif n.startswith('Passive'):driver=Y(28,0,2.3,-175,-75.5)
 else:driver=C((x+u)/2,(y+v)/2,1.8,w,w+90)
 print(n,[k for k,b in g.items() if (driver^b).volume()>.01])
