from base import *
# Same boss, pilot depth and saddle stack as V9.7. Print the cap beside the posts.
body=B(11,6,22,12,0,2)
cap=B(11,24,22,10,0,2.4)
for x in (6,16):
 body+=C(x,6,3.9,1,10)
 body-=C(x,6,1.28,2.4,11)
 cap-=C(x,24,1.7,-1,3)
assert len((body+cap).decompose())==2
stl(Path('bench/Pilot.stl'),body+cap)
