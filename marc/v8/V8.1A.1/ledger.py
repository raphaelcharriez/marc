exec(open('weigh.py').read().split('for row in')[0])
baseline=list(csv.DictReader(open('../design/mass-study.csv')))
change=[]
for r in baseline:
 n=r['item'];w=float(r['grams']);side=n[:2] in ['R ','L '];p=Path('revised')/((n[2:] if side else n)+'.stl')
 if n.endswith('10_carrier'):change.append((n,w,0,w));continue
 if p.exists():
  v,a,c=geom(p);m=printmass(v,a)
  if n.startswith('L '):c[1]*=-1
  change.append((n,w,round(m,3),round(w-m,3)))
  add(n,m,*c,'V8.1A.1 proxy')
 else:add(n,w,*[float(r[k]) for k in 'xyz'],r['basis'])
exec('with open(\'mass-study.csv\''+open('weigh.py').read().split("with open('mass-study.csv'")[1])
with open('changes.csv','w') as f:
 w=csv.writer(f);w.writerow(['item','old_g','new_g','saved_g']);w.writerows(change)
