from parts import *
folder=Path('bench');folder.mkdir(exist_ok=True)
g=M()
for x,clearance in [(-17,.05),(0,.10),(17,.15)]:
 blank=B(x,0,10.6,14.8,0,15.1)-B(x,0,6+2*clearance,10+2*clearance,4,17)
 g+=blank
g+=B(0,0,51,21,0,4)
for i,x in enumerate([-17,0,17]):
 for j in range(i+1):g-=C(x+3*j-1.5*i,-8.9,1,-1,6)
stl(folder/'Socket-fit-mm.stl',g)
assert len(g.decompose())==1
print(g.bounding_box(),g.volume())
