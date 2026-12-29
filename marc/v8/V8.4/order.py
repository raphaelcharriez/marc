from pathlib import Path
from urllib.parse import quote_plus
from html import escape
import csv
rows=[]
def line(group,code,name,price,notes,count=1):
 link='https://www.pololu.com/product/'+str(code) if isinstance(code,int) else 'https://www.amazon.com/dp/'+code if len(code)==10 and code.startswith('B') else 'https://www.amazon.com/s?k='+quote_plus(code)+'&rh=p_85%3A2470955011'
 rows.append([group,name,count,price,round(count*price,2) if price else '',notes,link])
P='Pololu'
A='Prime offer'
C='Check before buying'
F='Filament if missing'
H='Hold • priced for comparison'
line(P,5142,'210:1 MP 6V back encoder',29.95,'One per side. Check availability before submitting.',2)
line(P,4763,'6-pin single-ended lead',3,'30 cm each. Route before cutting.',2)
line(P,1079,'3 mm hubs • pair',9.95,'Two hubs and set screws. Imperial wheel holes.')
line(P,1954,'M1.6 × 3 • six',3.71,'Four motor screws needed.')
line(P,1956,'#2-56 × 5/16 • 25',1.85,'Eight imperial hub screws. Do not substitute metric.')
line(P,2130,'DRV8833 carrier',10.95,'Headerless 12.7 × 20.32 board. Orient long axis along 22 mm allocation.')
line(A,'B0CRVJ7N8B','uxcell 6804-2RS • pair',6.79,'20 × 32 × 7 mm, two required for pitch.')
line(A,'B0B5XQZSZT','uxcell 6805-2RS • four',8.59,'25 × 37 × 7 mm. One neck bearing. Shim remains separate.')
line(A,'B0CJFSCRQD','uxcell 623ZZ • 15',6.99,'Six 3 × 10 × 4 mm. Test M3 shank and inner race contact. Only for revised wheels.')
line(A,'B0H66XZZ73','25 × 35 shim kit • 80',14.99,'Use ONE 0.50 mm ring only. Confirm actual thickness and flatness.')
line(A,'B0CS6VS1DJ','Waveshare ESP32-S3-Zero',11.51,'Headerless. Check board height and USB clearance. Different firmware target from Feather.')
line(A,'B0F31SWDP3','M3 × 14 socket • 120',5.49,'Twelve needed, eight core and four lid.')
line(A,'B07CMWNT95','M3 × 22 socket • 100',6.99,'One for left pivot. Verify nylon engagement.')
line(A,'B0FLKDZRSK','M3 × 40 socket • 50',5.96,'Two rear axles. Confirm sleeve lengths.')
line(A,'B0F1MSSVQP','M3 nylon locknuts • 150',4.99,'Five required for axles and pivot.')
line(A,'B0F1NK4QV5','M2.5 × 8 pan • ten',5.69,'Four for covers. Trial boss depth first.')
line(A,'B0BC1VH4XB','4 inch miniature ties • 200',3.99,'Keep loose on mock loom. Check width against slots.')
line(A,'B07L6JKJD1','5 mm × 1 mm foam tape • two',5.69,'For dummy spacing only. Verify material before PCB use. Too thick for 0.45 mm phone edge gap.')
line(C,'B0GDG2WGRV','M3 socket kit • 1015',7.99,'Confirm at least 4 × 8, 2 × 10, 2 × 16, 4 × 25 mm plus 12 plain nuts, 5.5 mm across flats.')
line(C,'B0DRYBNWWQ','M3 button kit • 630',8.99,'Four each of 6 and 8 mm. Check under-head lengths.')
line(C,'B0DMF4XHCZ','M2 Phillips pan kit • 550',7.99,'Need 5 mm ×2, 6 ×6, 8 ×12, 10 ×4, 16 ×4 and four nuts. Measure two stop heads ≤3.9 mm wide and ≤1.5 mm high.')
line(C,'B07D5TLKHF','M2 × 6 flat • ten',4.27,'All ten keepers. Verify 90° seats and flush fit.')
line(C,'B0HC72YYD3','M3 heat inserts • 150',9.99,'Confirm 4 mm length and 4.6 mm outside diameter, eight needed. Measure before melting.')
line(C,'B0H3GXSLYS','M2 × 14 Phillips • 50',5.99,'Flat-round listing. Only accept if flat underside, pan-equivalent clearance and actual horn thread match. Four required.')
line(C,'B0DXQ74VV6','SG92R positional 180° • ten',25.99,'Only one required. Verify 11 × 23 × 29 mm proxy, tabs and spline. Skip continuous-rotation versions.')
line(C,2798,'Pololu LSM6DSO carrier',19.95,'Optional replacement for 4503. 12.7 × 22.86 × 2.54 mm fits 23 × 26 footprint. Confirm pads, axis mapping and firmware. Do not buy both.')
for code,name,p in [('B0GHDT2TPN','White PETG 1 kg',9.99),('B0H2LSTF8N','Black PETG 1 kg',9.99),('B0H2VZKDNX','Transparent PETG 1 kg',9.99),('B0BNQGCXML','Black TPU 95A 500 g',14.99)]:line(F,code,name,p,'Skip if in stock. Check 1.75 mm profile and slicer usage.')
line(H,'B0GT8JHLLR','STS3215 alternate • HOLD',28.98,'Reserve only. No verified fit to ST3215 housing, 14 mm bolt circle, spline or connector. Use plate 00 rocker dummy instead.')
for st in [P,A,C,F,H]:print(st,sum(r[4] or 0 for r in rows if r[0]==st))
with open('Prime-Pololu.csv','w',encoding='utf-8-sig') as f:
 w=csv.writer(f);w.writerow(['Status','Item','Buy packs','Observed USD','Line USD','V8.4 fit checks','Listing or hold search']);w.writerows(rows)
s='''<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Marc V8.4 · Two-store order</title><style>body{font:16px/1.45 system-ui;max-width:890px;margin:auto;padding:16px;color:#123f40;background:#f7f4eb}header{background:#104548;color:white;padding:14px;position:sticky;top:0}section{background:white;border-radius:12px;padding:10px 18px;margin-bottom:20px}article{display:grid;grid-template-columns:1fr 88px;gap:12px;padding:11px 0;border-bottom:1px solid #ddd}small{display:block;color:#4d6060}a{color:#00625a;font-weight:600}input{font:inherit;width:76px;padding:4px}button{padding:7px}aside{background:#ffe7bd;padding:14px}h2{margin-bottom:5px}@media print{header{position:static;color:black}article{break-inside:avoid}}</style>
<small>MARC / V8.4 • NYC • UNPOWERED OFFICE BUILD</small><h1>Amazon Prime + Pololu</h1>
<header><b id=total></b><div id=status></div></header>
<p>Observed US prices for one order of each line, including four filament spools. Edit the full line amount in dollars. Use zero for supplies already available. Blank means unpriced. Confirm the selected offer has Prime delivery to your address and check the pack contents before paying. Prices and inventory may change.</p>
<p>Freight + consumables $ <input type=number id=ship min=0 step=.01 value=16> Tax % <input type=number min=0 step=.001 id=tax value=8.875> <button onclick="items.at(-1).value=28.98;update()">Reserve servo</button> <button onclick="resetCart()">Reset</button></p>
<aside>Includes $10 shipping and $6 office consumables as allowances. The unverified servo is excluded by default. Use the scenario button only to reserve its price. The conditional group includes a candidate IMU replacement and a positional servo multipack. Keep the base Galaxy S22, existing PLA-CF and workshop tools outside this budget. Use plate 03 blanks for the phone, battery, regulator and bus adapter. No powered-system purchases included.</aside>'''
for st in [P,A,C,F,H]:
 s+='<h2>'+st+'</h2><section>'
 for stage,n,q,p,t,note,url in rows:
  if stage!=st:continue
  label=str(q)+' × $'+format(p,'.2f')
  s+=f'<article><div><a href="{escape(url)}" target="_blank" rel=noopener>{escape(n)}</a> · {label}<small>{escape(note)}</small></div><div><input aria-label="{escape(n)}" type=number min=0 step=.01 placeholder="TBD" value="{0 if st==H else t}"></div></article>'
 s+='</section>'
s+='''<script>
const fields=[...document.querySelectorAll('input')],items=fields.slice(2);
function update(){let subtotal=items.reduce((a,b)=>a+Number(b.value),0)+Number(fields[0].value), rate=1+Number(fields[1].value)/100,margin=Math.floor((400/rate-subtotal+1e-8)*100)/100,missing=items.filter(b=>b.value==='').length;
document.getElementById('total').textContent='$'+(subtotal*rate).toFixed(2)+' including estimated tax • '+missing+' fields blank • servo fit pending';
document.getElementById('status').textContent=fields.some(f=>!f.validity.valid)?'Review inputs':margin<0?'Over budget. Reduce by $'+(-margin).toFixed(2)+' before tax':'Remaining before tax for missing parts and extra fees $'+margin.toFixed(2);
try{localStorage.v84two=JSON.stringify(fields.map(f=>f.value))}catch{}}
function resetCart(){fields.forEach(f=>f.value=f.defaultValue);update()}
try{JSON.parse(localStorage.v84two).forEach((x,i)=>fields[i].value=x)}catch{}
document.oninput=update;update()</script>'''
Path('Two-stores.html').write_text(s)
