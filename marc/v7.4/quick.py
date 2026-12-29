exec(open('../../../v7.4/fit.py').read().split('with open(out/')[0])
for z in [-2.2,0,2.2]:
 for yaw in [-8,0,4]:
  for n,g in {**rot,**sl}.items():
   if n in rot:g=g.translate((-28,0,0)).rotate((0,yaw,0)).translate((28,0,0))
   for sign in [-1,1]:
    obj=g if sign==1 else g.mirror((0,1,0))
    report('travel',n,obj.translate((0,0,z)),{n:h for n,h in fixed.items() if n.startswith(('Power','Bolt','Nut','TrayBolt','15_','26_'))})
