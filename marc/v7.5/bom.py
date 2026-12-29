import csv
rows=[]
def add(stage,item,q,c,url='',note=''):
 q=int(q);c=float(c) if c!='' else ''
 rows.append([stage,item,q,c,round(q*c,2) if c!='' else '',url,note])
for g,n,q,c,total,url in list(csv.reader(open('../v7.3/BOM.csv')))[1:]:
 if n.startswith(('Fasteners','Material','Fusing')):continue
 stage='Core'
 if g in ('Charging','Power') and '30607000' not in n:stage='Mobile'
 if g=='Upgrade':stage='Springs' if 'LCM' in n else 'IMU'
 add(stage,n,q,c,url if url!='estimate' else '', 'Allowance' if url=='estimate' else 'Prior listing, verify stock')
old=list(csv.reader(open('../motion-lab/suspension/P2/FirstBuild/Shopping.csv',encoding='utf-8-sig')))[1:]
for g,n,q,c,t,url in old:
 if 'KB3D' in n:add('Core','M3 inserts Ø4.6 × 4',11,c,url,'Eight installed and three fit trials')
 if g=='Fasteners' and 'Fixture' not in n:
  if n.startswith('4783'):n='4783 M3 nuts, 4 guides and 8 disc seats'
  if n.startswith('7219'):n='7219 M3 × 8 button, 4 outer and 2 carrier'
  add('Core',n,int(q)*2+(2 if n.startswith('7219') else 0),c,url,'Verify on hardware')
 if 'Fixture' in n or 'Korad' in n or 'USB-C data' in n or 'hold button' in n:add('Bench',n,q,c,url,'Workshop, outside robot total')
for sku,n,q,c in [(6854,'M2.5 × 8 flat • tray',4,.07),(18058,'M2.5 nut • tray',4,.08),(15293,'M3 × 35 button • hood',4,.14),(6821,'M2.5 × 8 pan • panel, bezel, collar',12,.05),(17861,'M2.5 × 14 pan • back',4,.07),(7221,'M3 × 12 button • upper posts',2,.07)]:
 add('Core',str(sku)+' '+n,q,c,'https://boltdepot.com/Product-Details?product='+str(sku),'Check depth and head seats before buying')
for n,q,c in [('M2 × 6 phone bridges, provisional',4,.10),('M2 × 10 ear through screws and nuts, trial sets',4,.20),('M2 × 6 stop and underside spindle, trial head styles',4,.10),('M3 × 10 flat lower posts',2,.12),('0.45 mm thrust shim ID25.2 OD28',1,1.5),('Soft pads, insulated backing, tape and ties',1,4),('Wire, connectors, filtering and bus leads',1,10),('Consumed material including gauges and support allowance',1,29)]:
 add('Core',n,q,c,'','Planning allowance, verify head clearance / fit')
add('Core','30603003 • 8.4 V servo rail',1,24.99,'https://www.hobbywingdirect.com/collections/aircraft/products/ubec-10a','Bench first, reserve mounting and ventilation')
add('Mobile','XT30 leads, inline fuse hardware and button',1,10,'','Allowance only, rating pending')
add('Hold','Independent DC disconnect, per-cell trip, protection and mounting',1,'','','Unpriced • required before mobile power')
add('Hold','Branch protection and surge management',1,'','','Confirm with load and braking tests')
add('Bench','NKK M2021SS1W01 maintained cutoff',1,7.70,'https://www.digikey.com/en/products/detail/nkk-switches/M2021SS1W01/27520463','Only for ≤3 A isolated bench trials. Verify rating and freight')
add('Bench','DC branch fuses, rated wiring, insulated fixture, guard, meter, scope, simulator, USB-C source and LiPo charging enclosure',1,'','','Check workshop stock')
rows.sort(key=lambda x:['Core','Springs','IMU','Mobile','Hold','Bench'].index(x[0]))
with open('Shopping.csv','w',encoding='utf-8-sig') as f:
 w=csv.writer(f);w.writerow(['Group','Item','Count','Unit USD','Total USD','URL','Notes']);w.writerows(rows)
for stage in ['Core','Springs','IMU','Mobile','Bench']:
 print(stage,round(sum(i[4] or 0 for i in rows if i[0]==stage),2))
