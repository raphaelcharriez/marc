from pathlib import Path
p=Path('drive.py');s=p.read_text().replace("outer=old", """for y in [-4.5,4.5]:
 inner+=ring(F,1.96,.98,-3.66,-2.8,y)
outer=old""").replace("core=old('04_front_core')", """core=importmesh(Path('../../../v3/module/scene/04_front_core.stl')).translate((F,0,0))-C(F,0,19.2,-1,8.5)""").replace("dx*16,dy*16","dx*14.5,dy*14.5").replace("ring(x,2,1.55","ring(x,1.99,1.55").replace(",-6.65,-3.65",",-5.8,-2.8").replace(",-3.65,-2.35",",-2.8,-1.5").replace('for name in [\'624',"""for j,(x,y) in enumerate([(21,0),(35,0),(28,7),(28,-7)]):
 body['clamp_screw'+str(j)]=C(x,y,1,-14.1,-4.1)+C(x,y,2,-4.1,-2.4)
 body['clamp_nut'+str(j)]=C(x,y,2.35,-12.6,-10,6)-C(x,y,1.05,-13,-9)
for name in ['624""")
p.write_text(s)
