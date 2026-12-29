from parts import *
for n in ['inner','Guard 1']:
 g=read(Path('revised/'+n+'.stl'))
 print(n)
 for y in [64,66,68,69,70]:
  print(y,[(x,round((g^B(x,y,1,1,-5,5)).volume(),1)) for x in range(-33,-24)])
