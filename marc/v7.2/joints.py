# Add filleted skirt to the bearing collar, preserve the original inner stack
skirt=None
profile=[(28.45,33),(29,33.5),(30,33.5),(32,32.2),(35,30.6),(38,29.65),(41,29.2),(43,29.15),(45,30.5)]
for (a,r),(b,t) in zip(profile,profile[1:]):
 h=M.cylinder(b-a,r,t,144).translate((-2,0,a))
 skirt=h if skirt is None else skirt+h
skirt-=C(-2,0,28.7,27,46)
for k in [-1,1]:skirt-=M.cylinder(18,2.2,2.2,64,center=True).rotate((90,0,0)).translate((8,k*28,38.5))
fixed['27_collar']+=skirt
# Replace white inner tunnel with matte black stepped inlay
fixed['20_bezel']-=head(rr(151.4,76.4,17.2,-48,-38.65))
liner=rr(151,76,17,-44,-38.8)-M.batch_hull([rr(141.6+2*d,66.8+2*d,13+d,z,z+.05) for z,d in [(-45,1.7),(-44,1.7),(-43,.35),(-42,0),(-37,0)]])
fixed['21_mask']=head(liner)
# M2.5 pan head, counterbore in the pad, two keyed cap posts
def pin(x,y,z):
 return C(x,y,1.5,z+.45,z+3.45)+M.cylinder(.45,1.23,1.5,48).translate((x,y,z))
def disk(x):
 h=C(x,0,21.8,107.4,109.2)+M.cylinder(.65,21.8,21.15,128).translate((x,0,109.2))
 for j in [-10,10]:h+=pin(x,j,104.1)
 return h
panel=rot['08_cover']
for i,(x,d) in enumerate([(-18,1),(93,-1)]):
 q=x+11*d
 pad=C(x,0,22.5,105.55,107.4)+C(q,0,4.5,99.5,106)
 panel+=axial(pad)
 panel-=axial(C(q,0,1.43,97,108)+C(q,0,2.8,104.5,110))
 # finger-tool notch on underside
 panel-=axial(B(x,22,7,6,105.95,109))
 for j in [-10,10]:panel-=axial(C(x,j,1.5,102,109))
 rot['outer']-=axial(C(q,0,1.025,94,101))
 rot['Medallion'+str(i)]=axial(disk(x))
 rot['PanelScrew'+str(i)]=axial(C(q,0,1,96.5,104.5)+C(q,0,2.5,104.5,106.5))
rot['08_cover']=panel
# Rear cover plugs and screws. Local z axis runs aft.
def aft(g):return g.rotate((0,90,0))
plug=C(0,0,2.85,32.8,36)+C(0,0,3.45,36,36.85)
for k in [-1,1]:
 for t in [-1,1]:
  y=k*80;z=92+t*8
  fixed['PortPlug'+str((k,t))]=aft(plug.translate((-z,y,0)))
  fixed['BackScrew'+str((k,t))]=aft(C(-z,y,1,14,28)+C(-z,y,2.5,28,30))
for n in ['08_cover','outer','Medallion0','Medallion1','PanelScrew0','PanelScrew1']:
 g=rot[n];print(n,g.status(),len(g.decompose()),flush=True)
 stl(out/'rocker'/('rocker_'+n+'.stl'),g)
 for m,bounds in hits(g,{m:h for m,h in rot.items() if m!=n}):print('internal',n,m,bounds)
for n in ['20_bezel','21_mask','27_collar']:print(n,len(fixed[n].decompose()),flush=True)
