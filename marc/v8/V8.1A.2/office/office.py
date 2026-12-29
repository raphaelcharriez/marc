from pathlib import Path
import csv,html
from collections import defaultdict
h=html.escape
rows=[]
def add(g,name,need,qty,price,url,note):
 if type(url)==int:url='https://boltdepot.com/Product-Details?product='+str(url)
 rows.append([g,name,need,qty,price,round(qty*price,2),url,note])
add('Manual','6804-2RS • 20 × 32 × 7 mm',2,2,3.5,'https://jsbgreatbearings.com/product/6804-2rs-c3-emq-premium-rubber-seal-ball-bearing-abec-3-20x32x7-6804-2rs-6804rs/','JSB • 2–9 tier. Inspect seals and race width.')
add('Manual','M3 × 25 socket cap',4,6,.08,6384,'Crossmember • 2.5 mm key')
add('Manual','M3 hex nut',4,6,.05,4783,'5.5 mm flats • captive underneath')
add('Manual','M4 × 30 socket cap',4,6,.15,6400,'Two pivots + two stops • 3 mm key')
add('Manual','M4 nylon locknut',4,6,.08,4793,'7 mm flats • keep spares for reassembly')
add('Manual','M4 flat washer',2,4,.05,4514,'9 mm OD • passive pivots only')
add('Manual','M2 × 8 Phillips flat head',8,12,.06,6846,'90° countersunk • outer race keepers')
add('Manual','M3 × 16 socket cap',4,6,.12,22472,'Deck • 2.5 mm key')
add('Servo','ST3215 • SKU 22414 • 12 V',1,1,21.99,'https://www.waveshare.com/st3215-servo.htm?sku=22414','Confirm Ø19.2 horn, four M2 threads and center retainer included before paying.')
add('Servo','M2 × 14 Phillips pan',4,6,.06,6817,'Horn • verify usable depth first')
add('Servo','M2 × 5 Phillips pan',2,4,.08,17847,'Case • verify usable depth first')
add('Supplies','Inland PETG • 1 kg',1,1,11.99,'https://www.microcenter.com/product/503745/inland-175mm-petg-3d-printer-filament-1kg-plastic-spool-%2822-lbs%29-black','Micro Center • optional backup, check local price')
add('Tools','Metric hex key set',1,1,6.99,'https://www.harborfreight.com/hand-tools/screwdrivers-nutdrivers/hex-wrenches/metric-ball-end-hex-key-set-13-piece-61966.html','2.5 and 3 mm • use straight ends')
add('Tools','Precision Phillips set',1,1,5.99,'https://www.harborfreight.com/6-piece-precision-screwdriver-set-47823.html','Check #0 / #1 tip fit')
add('Tools','7 mm nut driver',1,1,7.99,'https://www.homedepot.com/p/203310564','M4 nylon nuts')
add('Tools','Digital caliper',1,1,24.99,'https://www.harborfreight.com/6-digital-caliper-with-metric-and-sae-fractional-readings-68304.html','6 inch • use metric mode')
add('Tools','4 in clamp',2,2,2.49,'https://www.harborfreight.com/hand-tools/clamps-vises/bar-clamps/4-in-to-6-in-bar.html','Two independent rail restraints')
for name,price in [('TAMB-2-.4',8.60),('TAMB-3-.5',5.30)]:add('Tools',name+' bottoming tap',1,1,price,'https://www.victornet.com/subdepartments/Metric-Taps/1310.html','Only if needed • borrow tap handle and starter taps')
with open('Shopping.csv','w',encoding='utf-8-sig') as f:
 w=csv.writer(f);w.writerow('Group Item Required Order Unit_USD Line_USD URL Notes'.split());w.writerows(rows)
totals=defaultdict(float)
for g,n,q,k,u,t,url,note in rows:totals[g]+=t
print(totals)
s='''<!doctype html><html lang=en><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Marc • Office build</title>
<style>
*{box-sizing:border-box}body{margin:auto;max-width:970px;background:#f8f6ef;color:#153636;font:16px/1.47 system-ui}section{padding:28px;margin:18px 0;border-radius:19px;background:white}h1,h2,h3{line-height:1.12;letter-spacing:-.04em}h1{font-size:42px;margin:12px 0}h2{font-size:30px;margin:10px 0 18px}h3{font-size:19px;margin:15px 0 6px}small{letter-spacing:.11em;font-weight:bold}small,a,b{color:#00645a}img{width:100%;border-radius:13px;display:block}main{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin:14px 0;align-items:center}article,aside{background:#e6f4ef;padding:13px;border-radius:10px;margin:12px 0}aside{background:#fff0d5}label{display:block;margin:7px 0}input{accent-color:#087268;width:15px;height:15px;vertical-align:middle}input[type=number]{width:70px;height:26px;color:inherit;background:white;border:1px solid #bbccc5;border-radius:5px;padding:3px}button{border:none;background:#12594f;color:white;border-radius:8px;padding:9px;cursor:pointer;margin:2px}table{border-collapse:collapse;width:100%;font-size:14px}td,th{padding:7px 4px;text-align:left;border-bottom:1px solid #d5dfda}td:last-child{text-align:right}td span{display:block;font-size:.9em;color:#48615e}li{margin-bottom:8px}p{margin:8px 0}.paper{display:none}.line{border-bottom:1px solid #748983;height:28px}output{font-weight:700} @media(max-width:680px){section{padding:14px}main{grid-template-columns:1fr}table{font-size:12px}input[type=number]{width:51px}td{padding:5px 1px}h1{font-size:32px}}@page{size:letter;margin:.48in}
@media print{body{font:10.4pt/1.34 Arial;background:white;-webkit-print-color-adjust:exact}section{padding:0;margin:0;break-before:page}section:first-child{break-before:auto}main{grid-template-columns:1fr 1fr}h2{font-size:25px}h3{font-size:16px}h1{font-size:34px}.screen,button{display:none!important}.paper{display:inline}a{color:#00645a}table{font-size:9.7pt}input[type=number]{width:52px;border:none}td,th{padding:5px 2px}img{max-height:225px;object-fit:contain}article,aside{padding:10px}label{margin:6px 0}li{margin:6px 0}}
</style>'''
def page(i,title):
 global s
 s+=('</section>' if i>1 else '')+f'<section><small>MARC &nbsp; / &nbsp; V8.1A.2-P &nbsp; · &nbsp; OFFICE BUILD &nbsp; / &nbsp; {i:02d}</small><h2>{title}</h2>'
def checks(lines):
 global s
 for x in lines:s+='<label><input type=checkbox class=done> '+x+'</label>'
page(1,'The no-drill rocker')
s+='''<main><img src="Bench.png"><div><h3>First trip goal</h3><p>Build a free-moving rocker with two passive bearings. Record travel in both directions and check for looseness after 20 gentle cycles. The optional servo is for a disconnected fit check only.</p><b>No aluminum, drill, battery, phone, wiring or bench supply required.</b></div></main>
<aside>Use only the plates in this office kit. The two clamp caps are now part of the printed beam. Old caps, the hollow tube, M2 × 25 pins and M2 nuts do not belong in this version.</aside>
<h3>Pack before leaving</h3>'''
checks(['Hardware from page 2, labeled by screw size. Bring the two actual 6804-2RS bearings.','About 500 g of dry rigid filament for the rig and 100 g for the beam, allowing for supports and retries. Check the slicer estimate.','Hardened abrasion-resistant nozzle compatible with your specific PLA-CF, plus the correct printer and filament profiles.','2.5 and 3 mm hex keys, #0 and #1 Phillips drivers, 7 mm nut driver or wrench, 5.5 mm wrench for loose M3 nuts.','Calipers, small square, marker, eye protection, support-removal tools, flat board, two clamps, soft blocks and small parts trays.','If available, M2 × 0.4 and M3 × 0.5 taps and handle for testing the printed pilots. Bring the downloaded ZIP and a way to transfer sliced files.'])
s+='''<article><b>If printer time is short</b><p>Print 01 and just key_test from 02. Check bearing fits, threads and the keyed joint before queueing the large parts. Bring home the labeled samples and measurements even if you cannot finish.</p></article>
<p class=screen><a href="Shopping.csv">Shopping CSV</a> · <a href="Print.csv">Print manifest</a> · <a href="Measurements.csv">Test log</a> · <a href="Marc-Office.blend">Blender scene</a> · <button onclick="print()">Print guide</button></p>
<p class=screen id=status></p>'''
def shop(part):
 global s
 s+='<table><tr><th>Buy</th><th>Item · click for supplier</th><th>Need</th><th>Order</th><th>USD each</th><th>Line</th></tr>'
 for i,(g,n,q,k,u,t,url,note) in enumerate(rows):
  if g not in part:continue
  s+=f'<tr data-group="{g}" class=buy><td><input aria-label="Include {n}" type=checkbox {"checked" if g=="Manual" else ""}></td><td><a href="{url}">{n}</a><span>{note}</span></td><td>{q}</td><td><input aria-label="Order {n}" type=number value="{k}" min=0 step=1></td><td><input aria-label="Price {n}" type=number min=0 step=.01 value="{u:.2f}"></td><td>${t:.2f}</td></tr>'
 s+='</table>'
page(2,'Shopping list · US dollars')
s+='''<p>Order quantities include spare fasteners. Prices are supplier snapshots before shipping and tax. Links open the products. Order by dimensions and check the checkout total.</p><h3>Required · JSB and Bolt Depot</h3>'''
shop(['Manual'])
s+='<h3>Optional · disconnected servo trial</h3>'
shop(['Servo'])
s+=f'''<aside>Manual hardware <b>${totals['Manual']:.2f}</b> · With servo and matching screws <b>${totals['Manual']+totals['Servo']:.2f}</b>. No spare servo horn priced. Confirm the <a href="https://docs.waveshare.com/ST3215_Servo">12 V variant and matching horn</a> with the seller before buying.</aside>
<article class=screen><button onclick="preset(0)">Manual</button><button onclick="preset(1)">Add servo</button> <button onclick="preset(2)">Select all</button><p>Enter actual quantities and unit prices. Check tools below only if missing. Shipping USD <input type=number id=ship min=0 value=0 step=.01> Tax % <input type=number id=tax min=0 value=8.875 step=.001> <a href="https://portal.311.nyc.gov/article/?kanumber=KA-01675">NYC estimate</a></p><output id=total></output><p id=warn></p></article>'''
page(3,'Borrow first · tools and materials')
shop(['Supplies','Tools'])
s+='''<h3>Choose filament by part</h3>
<p><b>Crossmember and key_test</b> · Your PLA-CF is a good candidate for a room-temperature, unpowered fit trial. Use the same material and profile on both. The fiber-filled beam is a new experiment. Its stiffness and durability are unmeasured.</p>
<p><b>Rails, pivots and deck</b> · Start with ordinary PETG if available. For a geometry-only trial, plain PLA can also reveal fit problems. Retest pilots when changing material. Do not assume a brittle printed thread can take the same load as a metal insert.</p>
<aside><b>Nozzle check</b> · Use the actual spool maker’s guidance. For <a href="https://store.bblcdn.eu/s8/default/aefa8303ad8d40248b0d86dfdad46518/Bambu_PLA-CF_Technical_Data_Sheet_V3.pdf">Bambu PLA-CF</a> specifically, the sheet lists 0.4, 0.6 and 0.8 mm nozzles. Check the <a href="https://cdn1.bambulab.com/filament/filament-guide/250123/filament-guide-en.pdf">Bambu filament guide</a> for nozzle material. Prefer hardened steel for abrasive filament. Do not use a generic PLA temperature preset for an unidentified blend. If compatibility is unknown, use plain filament for fit only.</aside><p>Tool prices are replacements, separate from the prototype budget. Workshop board, square, markers, PPE and existing filament are assumed on hand. Local pickup and inventory are unconfirmed.</p>'''
page(4,'Slice and print in order')
s+='''<p>Unzip the entire kit. In Bambu Studio open each generic 3MF as separate objects. Select the actual printer, plate, installed nozzle and filament. Preserve millimeters and 100% scale. Keep the supplied orientations. No machine G-code is provided.</p>
<article><b>Starting profile</b> · For 0.4 mm PETG, try 0.16 mm layers, four walls, five top and bottom layers and 35% infill. For the PLA-CF beam, start from the matched filament profile, five walls, six skins and 45% gyroid. Preview complete perimeter paths around the keys and holes. Adjust to your nozzle. Confirm time, filament, bed adhesion and supports before sending.</article>'''
for i,(n,t,desc) in enumerate([
('01-Fit','8 pieces','Print seat_test, bearing_test, pilot_test, case_test and four usable parts. Save L_hub and L_flange for the left pivot and R_boss and R_backer for a later servo trial. Keep the thin backer flat.'),
('02-Printed-key','2 pieces','First print key_test alone. Use the full crossmember after the small key fits. Print broad flat face down, keys facing up, no supports in holes. Check 136 mm finished length and 124.4 mm between end bolt-row centers.'),
('03-Frame','4 pieces','Print the two rails and both orange stop sleeves. The outer faces lie flat. Check sideways nut pockets and crossmember fastener bores for sag. Do not trap support inside them.'),
('04-Pivot','6 pieces','Carriers, keepers, R_manual_hub and R_manual_flange. The bearing recesses face up. Check the keeper countersinks and the two extra case holes in the right carrier.'),
('05-Deck','1 piece','Print the deck top down. Support the overhanging C-shaped servo ledge. Inspect the support preview from the open side and confirm it can be removed. Do not leave debris in the servo space.')],1):
 s+=f'<h3><a href="plates/{n}.3mf">{i:02d} · {n[3:]}</a> &nbsp; / &nbsp; {t}</h3><p>{desc}</p>'
s+='''<aside><b>Do not mix the files.</b> Five plates contain 21 objects. The STL folder duplicates the same geometry. If you use individual files, print one of each. The full manual configuration uses 14 printed parts. The remaining seven are gauges and servo conversion parts.</aside>'''
old=Path('../Start.html').read_text().splitlines()
page(5,'Check the fit before printing the frame')
s+='''<img src="Lock.png" style="max-height:300px;object-fit:contain"><h3>01 + 02 &nbsp; / &nbsp; Three checks before committing</h3>'''
checks(['Seat the 6 mm printed key in the 6.34 mm slot of seat_test. The shoulders should sit flush without rocking. Slide two M3 × 25 screws through and engage the captured M3 nuts by hand. Snug evenly, inspect for cracks and recover the hardware.',
'Try a 6804 bearing in bearing_test. Push only on the outer ring. It should seat squarely without a hammer or obvious side play. Check L_hub in the inner ring. The journal should slide through without binding.',
'Try M2 × 8 in the 1.70 mm pilot and M3 × 16 in the 2.56 mm pilot of pilot_test. Start by hand. Back out after a few turns. The M3 screw is longer than the test hole. Do not drive it home.'])
s+='''<aside>If a fit fails, check first-layer flare, supports and scale. Record actual dimensions and adjust only the affected fit. Reprint that gauge before continuing. Never pull misaligned parts together with the screws.</aside><p>Print the full beam once, then plates 03–05. Reject lifted corners, split layers at the roots or a bowed beam. Weigh the finished beam and record the slicer settings.</p>'''
page(6,'Build two free pivots')
s+='<main><img src="Passive.png"><img src="Stop.png"></main>'+old[24].split('</div>')[0]+''.join(old[25:28]).split('</div>')[0]+'<h3>Rear stops · one per rail</h3>'+old[30]+old[31]
page(7,'Join the rails and test by hand')
s+='''<ol><li>Stand both assemblies upright. Center the beam between the rails with its keys in the seats. Leave about 0.5 mm clearance at each end to the inner rail face. Insert four M3 nuts in the pockets. Start four M3 × 25 through the integral pads. Leave loose.</li>
<li>Fit the deck flat face up with the servo cradle on the right. Start four M3 × 16 into the carrier pilots. Square the rails, then snug deck and beam screws a little at a time in diagonal order. Check full seating, free rotation and equal rail spacing front and rear.</li>
<li>Mark each joint and screw with witness lines. Secure both rails separately to a flat board with padded clamps clear of moving parts. Keep fingers away from stops. Move the empty deck gently from its center.</li></ol>
<h3>Record in <a href="Measurements.csv">Measurements.csv</a></h3>
<p>Mark two points 80 mm apart along each deck edge. Measure front minus rear height on each side and subtract that side’s neutral reading. Angle = arcsin(corrected rise / 80). Compare sides at the same pose.</p>
<article class=screen>Corrected rise (mm) <input id=rise type=number value=8.36 step=.01> <b id=angle></b></article>'''
checks(['Sweep each direction to 3°, 5° and 6° (4.19, 6.97 and 8.36 mm). Stop on scraping, sticking, joint slip or a visibly twisting frame.',
'Approach first contact gently in both directions. Expect the sleeve near 7.5° (10.44 mm). Record both sides. Reject other contact, missing stops or contact inside ±6°. Do not push past 8°.',
'Make 20 slow cycles between ±5°. Return to the neutral reference by hand. Recheck heights, seams, hardware and bearing play. Stop on any cracks, drift or loosening.'])
s+='''<aside><b>Manual fit only.</b> The CAD sweep checked ±8° in 0.25° increments. It cannot predict layer failure or creep. Before powered use, separately measure beam and joint twist under controlled torque. Proposed target ≤0.5° at 0.365 N·m. No load qualification on this trip.</aside>'''
page(8,'Optional · disconnected servo fit')
s+='<main><img src="Open.png"><img src="Servo.png"></main>'+''.join(old[40:45]).split('</div>')[0].replace('tube clamp','printed beam joint')
s+='''<aside>Leave power disconnected. Do not rotate the assembled servo by hand. Remove the servo and restore both manual pivots before repeating any sweep.</aside>'''
Path('Start.html').write_text(s+'''</section><script>
const rows=[...document.querySelectorAll('.buy')], el=id=>document.getElementById(id), boxes=[...document.querySelectorAll('.done')];
function preset(i){rows.forEach(r=>r.querySelector('input').checked=i===2||r.dataset.group==='Manual'||i===1&&r.dataset.group==='Servo');update()}
function update(){let sum=0,w=[];
rows.forEach((r,i)=>{let [c,q,p]=r.querySelectorAll('input'),v=q.value*p.value;r.lastElementChild.textContent='$'+v.toFixed(2);if(c.checked){sum+=v;if(+q.value<+r.cells[2].textContent||!q.validity.valid||!p.validity.valid)w.push('Check '+r.cells[1].firstChild.textContent);if(!i&&(q.value<2||q.value>9))w.push('Recheck bearing tier price')}});
el('total').textContent='$'+sum.toFixed(2)+' before shipping and tax · $'+((sum+Number(el('ship').value))*(1+el('tax').value/100)).toFixed(2)+' estimated delivered';el('warn').textContent=w.join(' / ');
el('angle').textContent=Math.abs(el('rise').value)<=80?(Math.asin(el('rise').value/80)*180/Math.PI).toFixed(2)+'°':'Check rise';
el('status').textContent=boxes.filter(x=>x.checked).length+' / '+boxes.length+' checked';
try{localStorage.marc812p=JSON.stringify(boxes.map(x=>x.checked))}catch{}}
try{JSON.parse(localStorage.marc812p).forEach((v,i)=>boxes[i].checked=v)}catch{}
document.addEventListener('input',update);update()</script>''')
p=Path('Print.csv')
lines=p.read_text().splitlines()
p.write_text('\n'.join([lines[0]]+sorted(lines[1:]))+'\n')
Path('Measurements.csv').write_text('Stage,Material and settings,Beam g,Left corrected mm,Right corrected mm,First contact,Pass or fail,Notes\n'+''.join(x+',,,,,,,\n' for x in ['Key','Bearing','Pilots','Neutral raw','+3','-3','+5','-5','+6','-6','Positive stop','Negative stop','After 20 cycles']))
