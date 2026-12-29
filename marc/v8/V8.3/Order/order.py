import csv,html,json
from pathlib import Path
url=[r[5] for r in csv.reader(open('../../../v7.5/Shopping.csv'))]
rows=[]
def add(stage,shop,item,need,buy,price,link,note):
 rows.append([stage,shop,item,need,buy,price,round(price*buy,2),url[link] if type(link)==int else link,note])
def office(*a):add('Office',*a)
for i,n,q,p,h,name in [[6384,4,6,0.08,"Beam","M3 × 25 socket"],[4783,12,16,0.05,"4 beam + 8 disc","M3 hex nut"],[18867,1,2,0.07,"Left pivot","M3 × 22 socket"],[4792,5,7,0.07,"Axles + left pivot","M3 nylon locknut"],[22472,2,3,0.12,"Front axles","M3 × 16 socket"],[22477,2,3,0.3,"Rear axles","M3 × 40 socket"],[24894,12,16,0.12,"8 cores + 4 lid","M3 × 14 socket"],[21971,8,10,0.09,"1079 hubs only","#2-56 × 5/16 pan"],[7218,4,6,0.06,"Inner bridge","M3 × 6 button"],[7219,4,6,0.06,"Outer bridge","M3 × 8 button"],[6821,4,6,0.05,"Shell trial. Check boss depth","M2.5 × 8 pan"],[6845,10,12,0.06,"Keepers. Heads must be flush","M2 × 6 flat 90°"],[17847,2,4,0.08,"Servo case trial","M2 × 5 pan"],[6817,4,6,0.06,"Horn trial","M2 × 14 pan"],[6380,2,4,0.06,"Pack bar","M3 × 10 socket"],[6814,12,16,0.05,"2 bay + 2 spindle + 4 collar + 4 bezel","M2 × 8 pan"],[6379,4,6,0.06,"Shelf","M3 × 8 socket"],[6813,6,12,0.05,"4 phone bridges + 2 stop. Screen heads before installing","M2 × 6 pan"],[6818,4,6,0.06,"Back cover","M2 × 16 pan"],[6815,4,6,0.05,"Ear flanges","M2 × 10 pan"],[18057,4,6,0.07,"Ear flanges","M2 hex nut"]]:
 office('Bolt Depot',name+' • '+str(i),n,q,p,'https://boltdepot.com/Product-Details?product='+str(i),h)
office('Bolt Depot','Mini ties 4 in • 26649','12',1,1.45,'https://boltdepot.com/Product-Details?product=26649','One bag of 100. Pass narrow edge through slots.')
for i,name,n,q,p,h in [
(1,'5142 motor with encoder',2,2,29.95,'210:1 MP 6 V, back connector. Check stock and shaft.'),
(2,'4763 encoder lead',2,2,3,'One per drive motor.'),
(3,'1079 hub pair',2,1,9.95,'Two 3 mm hubs. Confirm set screws included.'),
(4,'1954 M1.6 × 3 screws',4,1,3.71,'Pack of six for motor faces.'),
(12,'2130 DRV8833',1,1,10.95,'Bare board. Fit before soldering headers.')]:office('Pololu',name,n,q,p,i,h)
office('JSB','6804-2RS • 20 × 32 × 7',2,2,3.50,6,'Both rocker sides. Price valid for 2–9 only.')
office('JSB','6805-2RS • 25 × 37 × 7',1,1,5.90,8,'Neck bearing. Thrust shim separate.')
office('eBay','624ZZ • 4 × 13 × 5',6,1,9.99,7,'10-pack • alab.design. Plain shielded. Avoid the flanged F624.')
office('K&S','4 mm OD brass • 0.45 wall','83.2 mm',1,9.99,9,'Three 300 mm lengths. ID nominal 3.10. Cut two each 10.8 and 30.8 mm after measuring.')
office('K&S','5 mm OD brass • 0.45 wall','30 mm',1,10.99,10,'Three 300 mm lengths. ID nominal 4.10. Cut six 2 and two 9 mm spacers. Check slip fit before cutting.')
office('KB-3D','M3 × 4.6 OD × 4 insert',8,12,.09,17,'Eight bridge inserts plus four for practice. Verify bore and insertion method first.')
office('Waveshare','ST3215 • 22414, 12 V',1,1,21.99,5,'One only. Select 22414. Confirm 19.2 mm disk, M2 threads at 14 mm PCD and center retainer. Use loose until verified.')
office('Adafruit','169 • SG92R micro servo',1,1,5.95,14,'Request supplied horns. Yaw coupling unresolved.')
office('Adafruit','5477 • ESP32-S3 Feather',1,1,17.50,11,'4 MB flash and 2 MB PSRAM. Use without headers for fit.')
office('Adafruit','4503 • LSM6DS3TR-C IMU',1,1,9.95,46,'Rotate 25.3 × 17.8 board to 17.8 × 25.3 in the 23 × 26 envelope. Check plug and axis mapping.')
office('Adafruit','5019 foam rectangles','4 pieces',2,.75,'https://www.adafruit.com/product/5019','Two per pack. 1.6 mm each. Use on dummies only, keep liner on. Too thick for phone lands or 1 mm PCB gap.')
def extra(*a):add('Stock',*a)
for id,name,p,h in [(503741,'White PETG',12.99,'Main body and gauges. Check slicer estimate before buying more.'),(503745,'Black PETG',12.99,'Mask. Borrow a short length if available.'),(503746,'Transparent PETG',14.99,'Two ear diffusers.'),(610047,'Black TPU',24.99,'Tires and plugs. Check flexible filament compatibility.')]:
 extra('Micro Center',name+' • '+str(id),'1 kg',1,p,'https://www.microcenter.com/product/'+str(id)+'/inland',h+' Regular price budget, check local stock.')
extra('Office stock','PLA-CF • beam and key','1 spool on hand',1,0,'','Already owned. Use matched abrasion-resistant nozzle.')
extra('KB-3D','5952 foam tape 10 mm × 3 m',1,1,10.99,'https://kb-3d.com/store/inserts-fasteners-adhesives/341-3m-vhb-foam-tape-10mm-3-meter-roll-5952-1634423904035.html','Optional 1.1 mm roll. Use as a pad sample with liner. Permanent adhesive. Keep away from phone and cells.')
extra('Office stock','Thin tape, 1 mm insulating pads, soft edge shims, cord','1 kit',1,6,'','Allowance. Use scrap for the dummy. Front gap ~0.45 mm, rear ~1.05 mm. Measure first.')
add('Quote','Custom','25.2 ID × 28 OD × 0.45 mm thrust shim',1,1,10,'https://www.northernindmfg.com/quick-turnaround-shim-manufacturer/','Budget placeholder only. Request one, confirm dimensions, flatness and shipping. No matching stocked washer verified. Hold neck assembly until sourced.')
def later(*a):add('Later',*a)
later('Adafruit','1655 • 5050 RGB pixels',4,1,4.50,'https://www.adafruit.com/product/1655','10 loose 5 mm LEDs. Carrier, buffer and wiring still required.')
later('Waveshare','Bus Servo Adapter A',1,1,4.99,13,'Hold. Verify board, connectors and case against 19 × 39 × 27 dummy.')
later('GetFPV','Tattu 650 mAh 3S XT30',1,1,17.99,47,'Reference dimensions only. Pack and lead clearance, retention, charging and protection unapproved.')
later('HRP','Hobbywing 30607000',1,1,13.99,'https://www.hobbyrecreationproducts.com/collections/hobbywing-electric-accessories/products/hwi30607000-ubec-5a-v2-air-2-8s','Reference only. No confirmed fit or rail selection.')
later('Pololu','2813 HP switch',1,1,8.95,48,'Prior candidate, not a complete disconnect or battery protection system.')
later('Unspecified','Loom, connectors, fuse, cutoff, power conversion and protection',1,1,35,'','Planning allowance only. No approved parts list. A compatible charger and shop tools are excluded.')
cols=['Stage','Store','Part','Needed','Order units','USD per order unit','Line USD','Link','Fit and pack notes']
with open('Shopping.csv','w',encoding='utf-8-sig') as f:
 w=csv.writer(f);w.writerow(cols);w.writerows(rows)
for x in dict.fromkeys(r[1] for r in rows):print(x,round(sum(r[6] for r in rows if r[1]==x and r[0]=='Office'),2))
for st in ['Office','Stock','Quote','Later']:print(st,round(sum(r[6] for r in rows if r[0]==st),2))
s='''<!doctype html><html lang=en><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Marc 8.3 | Office order</title>
<style>*{box-sizing:border-box}body{max-width:1040px;margin:auto;padding:24px 3%;font:16px/1.48 system-ui;background:#f7f4eb;color:#123435}h1{font-size:36px;margin:4px 0}h2{font-size:23px}h3{margin:0 0 12px}small{display:block;font-size:13px;color:#49645f}button,input{font:inherit;padding:6px;border:1px solid #adc5bf;border-radius:7px;background:white;color:#134d45}input[type=number]{width:78px}input[type=checkbox]{accent-color:teal;transform:scale(1.25)}button{cursor:pointer;margin:3px}button:hover{background:#deeee9}a{color:#08675f;font-weight:600}section,article{margin:14px 0;padding:16px;border-radius:12px;background:white}aside{background:#ffedcd;padding:14px;border-radius:12px}header{position:sticky;top:0;background:#103d3b;color:white;padding:13px;border-radius:12px;z-index:3}header strong{font-size:22px}label{display:inline-block;margin:6px}b{color:#006053}div.row{display:grid;grid-template-columns:24px 1fr 80px 80px 75px;gap:9px;align-items:center;border-top:1px solid #dce8e4;padding:9px 0}i{font-style:normal;text-align:right}nav{display:flex;gap:10px;flex-wrap:wrap}section{scroll-margin-top:140px}summary{cursor:pointer}.alert{color:#ffd085} @media(max-width:680px){body{padding:10px;font-size:14px}div.row{grid-template-columns:24px 1fr 1fr 68px}.part{grid-column:2/-1}.qty{grid-column:2}header strong{font-size:17px}section{padding:10px}}@media print{header{position:static;color:black}button,nav{display:none}div.row{break-inside:avoid}h3{break-after:avoid}body{font-size:10pt}input{border:none}small{font-size:9pt}}</style>
<small>MARC &nbsp; / &nbsp; V8.3 &nbsp; • &nbsp; NEW YORK CITY &nbsp; • &nbsp; USD</small><h1>Office order</h1>
<p>The unpowered office build uses printed substitutes for the S23, battery and power boards. Use your existing PLA-CF. Phone, printer, bench equipment, charger and tools are outside the robot budget. No orders placed.</p>
<header><strong id=balance></strong><div id=breakdown></div></header>
<article><button onclick="preset(0)">First print · two stores</button><button onclick="preset(1)">Office parts</button><button onclick="preset(2)">Office + new stock + shim</button><button onclick="preset(3)">Include powered forecast</button><button onclick="resetAll()">Reset prices</button>
<p><label>Total shipping $ <input id=ship type=number min=0 step=.01 value=50></label><label>Tax % <input id=tax type=number min=0 step=.001 value=8.875></label><label>Budget $ <input id=budget type=number min=0 value=400></label></p>
<small>Shipping is a planning amount across all selected sellers. Replace it with actual checkout totals, especially on the two-store setting. Add any duties and fees. Presets change selections only. Price and quantity edits stay until reset. <a href="https://portal.311.nyc.gov/article/?kanumber=KA-01675">NYC rate</a> · <a href="https://www.tax.ny.gov/pubs_and_bulls/tg_bulletins/st/shipping_and_delivery_charges.htm">Delivery tax</a> · <a href="Shopping.csv">Original CSV</a></small></article>
<aside><b>Before you order</b> · Check delivery dates and backorders first. Verify the ST3215 horn and insert bore. Bolt Depot M2 pan heads can be 3.7–4.0 mm wide and 1.4–1.6 mm tall. Measure the spares and select two no larger than 3.9 × 1.5 mm for the stop. If none qualify, leave it off. Do not force a screw into the cap. The custom shim needs a quote. No powered parts in the green-light office scope.</aside>
<article id=vendors></article><nav id=nav></nav><p>Each checkbox includes one line in the budget. Fields are purchase quantity and price per piece or pack. Uncheck anything you already have. Vendor links open in a new tab. Verify shipping, taxes and lead time at checkout.</p>'''
stages={'Office':'01  /  Office parts · $205.29','Stock':'02  /  Stock check · up to $82.95 in this plan','Quote':'03  /  Unquoted shim · $10 placeholder','Later':'04  /  Powered forecast · do not order yet'}
e=html.escape
for k,(stage,title) in enumerate(stages.items()):
 s+='<h2>'+title+'</h2>'
 if k==3:s+='<p>These are reference candidates from the earlier design and an allowance for unresolved items. They do not constitute a complete or validated power system. Never substitute a live pack for a dummy to check the fit.</p>'
 for shop in dict.fromkeys(x[1] for x in rows if x[0]==stage):
  s+=f'<section id="v{rows.index(next(x for x in rows if x[0]==stage and x[1]==shop))}"><h3>{e(shop)}</h3>'
  for i,(st,v,name,need,q,p,line,link,note) in enumerate(rows):
   if st!=stage or v!=shop:continue
   a=f'<a target="_blank" rel="noopener" href="{e(link)}">{e(name)}</a>' if link else e(name)
   s+=f'''<div class=row data-store="{e(shop)}" data-stage="{k}"><input aria-label="Include {e(name)}" type=checkbox><div class=part>{a}<small>Need {need} · {e(note)}</small></div><input class=qty aria-label="Order units {e(name)}" type=number value="{q}" min=0 step=1><input aria-label="Unit price {e(name)}" type=number min=0 step=.01 value="{p:.2f}"><i></i></div>'''
  s+='</section>'
s+='''<script>
const $=x=>document.getElementById(x),rows=[...document.querySelectorAll('.row')],fields=[...document.querySelectorAll('input')];
function preset(i){rows.forEach(r=>r.children[0].checked=i===0?['JSB','Bolt Depot'].includes(r.dataset.store):r.dataset.stage<=(i===1?0:i));calc()}
function resetAll(){fields.forEach(f=>f.value=f.defaultValue);preset(2)}
function money(x){return '$'+x.toFixed(2)}
function calc(){let sum=0,stores=new Map,invalid=fields.some(x=>x.type==='number'&&(!x.validity.valid||!x.value)),tier=false;
rows.forEach(r=>{let [c,b,q,p,t]=r.children,v=q.value*p.value;t.innerText=c.checked?money(v):'—';if(!c.checked)return;
if(b.textContent.includes('6804-2RS')&&(q.value<2||q.value>9))tier=true;
sum+=v;stores.set(r.dataset.store,(stores.get(r.dataset.store)||0)+v)});
let cost=sum+Number($('ship').value),tax=cost*$('tax').value/100,d=Number($('budget').value)-cost-tax;
$('balance').textContent=invalid?'Review numeric inputs':money(cost+tax)+' total · '+money(Math.abs(d))+(d<0?' over budget':' remaining');
$('balance').className=d<0||invalid?'alert':'';
$('breakdown').textContent=money(sum)+' parts + '+money(+$('ship').value)+' freight + '+money(tax)+' tax'+(tier?' • Reprice JSB quantity tier':'');
$('vendors').innerText=[...stores].map(([k,v])=>k+' '+money(v)).join('   •   ');
try{localStorage.marc83cart=JSON.stringify(fields.map(f=>f.type==='checkbox'?f.checked:f.value))}catch{}}
$('nav').innerHTML=[...document.querySelectorAll('section')].filter(s=>s.querySelector('.row').dataset.stage==0).map(s=>'<a href="#'+s.id+'">'+s.firstChild.innerHTML+'</a>').join('');
document.oninput=calc;let saved;try{saved=JSON.parse(localStorage.marc83cart)}catch{}if(saved?.length===fields.length){fields.forEach((f,i)=>{if(f.type==='checkbox')f.checked=saved[i];else f.value=saved[i]});calc()}else preset(2)</script></html>'''
Path('Order.html').write_text(s)
