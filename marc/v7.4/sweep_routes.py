exec(open('../../../v7.4/fit.py').read().split('with open(out/')[0])
exec((out/'harness.py').read_text())
def test(routes,body):
 objs={n:line(p,r) for n,(r,p) in routes.items()}
 for n,g in objs.items():
  yield n,round(sum(dist(a,b) for a,b in zip(routes[n][1],routes[n][1][1:])),2),' '.join(m for m,b in hits(g,{**body,**{k:v for k,v in objs.items() if k!=n}}))
with open(out/'cables.csv','w') as f:
 w=csv.writer(f);w.writerow(['slide_mm','angle_deg','path','span_mm','hits'])
 for z in [-2.2,-1.1,0,1.1,2.2]:
  for a in range(-8,5):
   routes={**powerpaths,**paths(1,z,a),**paths(-1,z,a)}
   body={**sl,**{n:g.translate((-28,0,0)).rotate((0,a,0)).translate((28,0,0)) for n,g in rot.items()}}
   right={n:g.translate((0,0,z)) for n,g in body.items()}
   pair={**fixed,**right,**{'L'+n:g.mirror((0,1,0)) for n,g in right.items()}}
   for n,l,err in test(routes,pair):w.writerow([z,a,n,l,err])
   f.flush()
