from layout import *
for z in [-13,-3,7]:
 print(z)
 for y in range(48,-51,-6):
  print('%3d'%y,''.join('.' if not next(hits(B(x,y,5,5,z,z+8)),None) else '#' for x in range(-33,105,5)))
