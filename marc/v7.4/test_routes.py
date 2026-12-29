exec(open('../../../v7.4/fit.py').read().split('with open(out/')[0])
exec((out/'harness.py').read_text())
allpaths={**powerpaths,**paths(1,0,0),**paths(-1,0,0)}
for n,(r,p) in allpaths.items():
 g=line(p,r)
 report('cable',n,g,{**fixed,**{m:line(l,t) for m,(t,l) in allpaths.items() if m!=n}})
 for s in [-1,1]:
  report('cable',n,g,{k:(v if s==1 else v.mirror((0,1,0))) for k,v in {**rot,**sl}.items()})
