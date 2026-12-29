exec(open('mass.py').read().split('root=Path')[0])
from collections import Counter
r=[i for i in csv.DictReader(open('analysis/components.csv')) if i['group']=='Print']
def key(n):
 if n.startswith('Left_'):n=n[5:]
 if n.endswith(('carrier','keeper')):n+='_R'
 return {'Tray74':'17_cassette','Cowl74':'26_cowl','Rails74':'15_rails','Hood74':'Power_Hood','Carrier':'Power_Carrier','Grommet':'Power_Grommet','Shelf':'Power_Shelf','RPanel':'08_cover','LPanel':'08_cover','ROuter':'outer','LOuter':'outer','P2_bridge':'bridge','01_inner':'inner','04_core':'core','Rear':'rear','Trim':'trim','Tread':'tire','Hub':'Medallion','carrier_R':'10_carrier','keeper_R':'13_keeper','Plug':'PortPlug','rear_collar':'collar93_0','nut_spacer':'spacer'}.get(n,n)
def normalize(n):
 if n[:2] in ('L ','R '):n=n[2:]
 if n.startswith(('Rlower','Llower','Rstop','Lstop','Rspacer','Lspacer')):return n[1:].rstrip('05')
 if n.startswith('Medallion'):return 'Medallion'
 if n.startswith('PortPlug'):return 'PortPlug'
 return n.replace('Ear-1','Ear1').replace('Shoe-1','Shoe1').replace('16_post-1','16_post1')
with open('analysis/trace.csv','w') as f:
 w=csv.writer(f);w.writerow(['plate','mesh','assembly','volume_delta_mm3'])
 for row in csv.DictReader(open('Print.csv')):
  if row['Use'] not in ['Installed','Spring only']:continue
  n=row['STL'];v=geom(Path('kit',n+'.stl'))[0]
  for j in range(int(row['Qty'])):
   x=next(t for t in r if normalize(t['item'])==key(n));r.remove(x)
   dv=round(v-float(x['solid_mm3']),2)
   w.writerow([row['Plate'],n,x['item'],dv])
   if abs(dv)>0.2:print(n,x['item'],dv)
assert not r
