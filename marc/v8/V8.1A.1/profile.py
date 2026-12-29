from parts import *
for n in ['core','rear','08_cover','outer','inner','trim']:
 p=Path('../../v7.4/rocker/rocker_'+n+'.stl')
 if not p.exists():p=Path('../../motion-lab/suspension/P2/scene/rocker_'+n+'.stl')
 g=read(p);print(n,g.bounding_box(),g.volume())
 if n in ['core','rear','08_cover']:
  for y in ([98,100,102,104,105,106] if n=='08_cover' else [75,77,79,81,83,85,87,90,92,93]):
   print(y,round(g.rotate((90,0,0)).slice(y+.01).area()))
