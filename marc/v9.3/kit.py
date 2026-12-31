from pathlib import Path as P
import csv,zipfile,xml.etree.ElementTree as E,shutil,html,json,io
def read(p):return list(csv.reader(open(p,encoding='utf-8-sig')))[1:]
def save(n,head,rows):
 with open(n+'.csv','w') as f:csv.writer(f,lineterminator='\n').writerows([head,*rows])
V=P('../v8');B=V/'V8.4';S=V/'S22';K=P('plates');K.mkdir(exist_ok=True)
files=list((B/'plates').glob('*.3mf'))+list((S/'plates').glob('*.3mf'))+list(P('../v9.2').glob('*.3mf'))
for i in range(5,10):files+=list((V/f'V8.{i}').glob('*.3mf'))
order='00 01 02 03 03S 00R 00C 00D 00E 07S 19 08L 08R 09L 09R 11 04R 05R 07 06 12 13S 14S 15 17 16 18 10L 10R'.split()
def code(p):
 s=p.stem.split('-')
 return s[0]+(s[1] if s[1] in ('L','R') else '')
drop={'Phone blank','Adapter blank','Bay bridge','R 11_boss','R 12_backer','Clamp-A','Clamp-B','hub13','hub14','disc13','disc14','Hub-14-16','Hub-13-10','Hub-13-16','Disc-13'}
parts=[];jobs=[]
for i,c in enumerate(order,1):
 p,=[p for p in files if code(p)==c]
 stage='Gauge' if i<=6 else 'Trial' if i<=10 else 'Dry build'
 name=f'{i:02}_'+p.name
 with zipfile.ZipFile(p) as src, zipfile.ZipFile(K/name,'w',8) as dst:
  for a in src.namelist():
   data=src.read(a)
   if a.lower().endswith('.model'):
    root=E.fromstring(data);E.register_namespace('',root.tag[1:].split('}')[0])
    res=root.find('{*}resources');build=root.find('{*}build');ids={};labels=[]
    for o in list(res):
     n=o.get('name')
     if n in drop:res.remove(o);continue
     num=f'P{len(parts)+1:03}'
     ids[o.get('id')]=num;labels.append(num+' '+n);o.set('name',labels[-1])
     vs=o.findall('.//{*}vertex')
     dims=[]
     for axis in 'xyz':
      vals=[float(v.get(axis)) for v in vs];dims.append(round(max(vals)-min(vals),2))
     parts.append([num,n,i,c,*dims,stage])
    for item in list(build):
     if item.get('objectid') not in ids:build.remove(item)
    assert len(build)==len(ids)>0
    jobs.append([i,c,stage,name,' · '.join(labels)])
    data=E.tostring(root,encoding='utf-8',xml_declaration=True)
   dst.writestr(a,data)
save('Parts',['ID','Part','Job','Plate','X mm','Y mm','Z mm','Stage'],parts)
save('Jobs',['Job','Plate','Stage','File','Contents'],jobs)
print(len(parts),len(jobs))
shop=[]; joints=[]
for area,n,count,note in read(B/'Hardware.csv'):
 if area in ['R servo','R horn','Phone','Lower bay','Board','Rocker']:continue
 joints.append([area,n,count,note])
joints.extend([
 ['Tray','M3 x 8 pan + M3 plain nut',4,'2.8 mm head radius, check height and grip'],
 ['R hub','M2 x 8 low pan',4,'Rail screw proxy. Printed holes unthreaded'],
 ['R horn','M2 x 10 low pan',4,'Drive proxy. Check horn, head and actual thread'],
 ['R horn','OEM center retainer',1,'Verify seated horn, screw and driver clearance'],
 ['Rocker','C018 and compatible horn',1,'Held. Use P005 as loose envelope only'],
 ['Phone','Bare Galaxy S22',1,'Owned. Start with P012'],
 ['Bay','Board, regulator and pack placeholders','1 each','P020 P011 P010'],
 ['Logic','S3 Zero, DRV8833, LSM6DSO','1 each','Headerless candidate layout']])
save('Hardware',['Joint','Item','Qty','Check'],joints)
for status,n,q,unit,total,note,url in read(B/'Prime-Pololu.csv'):
 if n.startswith(('M2 × 14','STS','SG92','White PETG')):continue
 phase='Fit' if n.startswith(('uxcell','25 ×','M3 × 40','M3 socket','M2 Phillips')) else 'Assembly'
 if status.startswith('Filament'):phase='Stock'
 if 'LSM' in n or 'DRV' in n or 'Waveshare' in n:phase='Electronics'
 if n.startswith('M2 Phillips'):note='Check low heads. M2 x 6 (6), x 8 (16), x 10 (8), x 16 (4), nuts (4). Includes provisional rocker hardware.'
 if n.startswith('M3 socket'):note='Check 4 x 8, 2 x 10, 2 x 16, 4 x 25, 16 nuts 5.5 AF. Check separate tray pan heads.'
 shop.append([phase,n,q,total,url,note])
for status,store,n,q,cost,url in read('../../shopping/First-order.csv'):
 if n.startswith(('SG92','Stemedu','2595')):
  shop.append(['Hold' if not n.startswith('SG92') else 'Electronics',n,q,cost,url,'Verify physical interface before ordering'])
for phase,n,q,note in [
 ('Stock','Ivory PETG, PLA and PLA-CF','stock','Use 02 only with matching hardened nozzle. PLA may replace PLA-CF for a fit trial.'),
 ('Stock','Bare S22',1,'Owned'),('Assembly','M3 x 8 low pan',4,'Check spares or source separately for cradle'),
 ('Assembly','Thin phone pads, removable tape, insulating pad and trial band material','set','Verify stack, avoid screen pressure. Two 2.5 mm wrap channels.'),
 ('Hold','Protected battery, matched charger and locking connector',1,'Pack envelope 58 x 31 x 16. No validated SKU'),
 ('Hold','Disconnect, fuse, wiring, connectors, strain relief and insulation','set','Size after measuring combined loads'),
 ('Hold','Drive, rocker, logic and neck power conversion','set','Rail currents, thermal margin and fit unresolved'),
 ('Hold','Addressable ear LEDs, buffer, decoupling and 10 kΩ fault pull-up','set','Four LED placeholders. Confirm module size and voltage'),
 ('Hold','Rocker bus and SG92R horn retention hardware','set','Check included parts and electrical levels')]:
 shop.append([phase,n,q,'','',note])
shop.sort(key=lambda r:['Fit','Assembly','Electronics','Hold','Stock'].index(r[0]))
save('Shopping',['Phase','Item','Packs or qty','Historical line USD','URL','Check'],shop)
for tag in ['Fit','Assembly','Electronics','Hold','Stock']:print(tag,sum(float(r[3] or 0) for r in shop if r[0]==tag))
