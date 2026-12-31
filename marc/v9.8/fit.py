from layout import *
jack=B(-13,0,14,48,-16,-2)
fuse=B(3,26,17,20,-15,7)
switch=B(86,22,15,22,-13,1)
paths={
'Battery':[(-.5,-35,-5),(-5,-35,-5),(-8,-32,-7),(-8.5,-28,-9),(-8.5,-24,-9)],
'Input':[(-8.5,24,-9),(-8.5,29,-9),(-9,32,-9),(-5.5,32,-9)],
'Fused':[(11.5,19,-13),(14,14,-13),(19,13.7,-13),(74,13.7,-13),(79,14,-10),(79,22,-6)],
'Return':[(-10,24,-4),(-10,28,-2),(-9,28,1),(-8,23,1),(-8,11,1),(-4,7,1),(-3,9,-4),(1,10,-11),(10,10.6,-14.7),(68,10.6,-14.7),(75,11,-10),(80,6,-6),(81,-9,-6)],
'Output':[(89,11,-6),(89,-9,-6)]}
new={'Jack':jack,'Fuse':fuse,'Switch':switch}
for n,p in paths.items():new[n]=line(p,2 if n=='Battery' else 1.25)
g.update(new)
def report():
 for n,a in new.items():
  print(n,[(k,np.round((a^g[k]).bounding_box(),1).tolist()) for k,v in hits(a,[n])])
if __name__=='__main__':report()
tray+=B(86,22,17,24,-16,-13)
tray+=B(3,26,18,21,-17.6,-15)
tray+=B(-13,0,15,46,-17.6,-16)
tool=C(86,22,3.6,-50,-13)
tray-=C(86,22,3.8,-21,-12)
for n in ['Fused','Return','Output']:
 tray-=line(paths[n],1.85)
g['A8 Tub']=tray
tray=max(tray.decompose(),key=lambda a:a.volume())
for x in [19,58]:
 tray+=B(x,9.25,14,1.5,-11,-7)+B(x,8.6,14,.7,-16,-9)
g['A8 Tub']=tray
