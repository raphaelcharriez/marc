from pathlib import Path as P
import csv,json,base64,re
U=json.loads(P('urls.json').read_text())
U['17993']=re.search(r'17993\]\((.*?)\)',P('../Parts.md').read_text())[1]
def img(name):
 f=P(name)
 return '<img src="data:image/'+('svg+xml' if name.endswith('svg') else 'png')+';base64,'+base64.b64encode(f.read_bytes()).decode()+'">'
def usd(n):return f'${n/100:.2f}'
titles=['Drive & suspension','Fasteners','Controls & power','Reusable bench supplies']
pages=[];tables=[];tot=[]
with open('Shopping.csv','w',encoding='utf-8-sig') as f:
 w=csv.writer(f);w.writerow(['Group','Item','Quantity','Unit USD','Extended USD','Source'])
 for i,g in enumerate(P('items').read_text().strip().split('\n-\n')):
  s='<table><tr><th>Have</th><th>Item · click for listing</th><th>Qty</th><th>Each</th><th>Buy</th></tr>';t=0
  for r in g.splitlines():
   k,q,p,n=r.split(' ',3);q=int(q);p=int(p);t+=p*q
   url=U.get(k,('https://boltdepot.com/Product-Details?product='+k if k.isdigit() else ('https://www.pololu.com/product/' if k[0]=='p' else 'https://www.adafruit.com/product/')+k[1:]))
   if i==1:n=k+' · '+n
   w.writerow([titles[i],n,q,p/100,q*p/100,url])
   s+=f'<tr><td><input type=checkbox id="{k}" value="{q*p}"></td><td><a target="_blank" href="{url}">{n}</a></td><td>{q}</td><td>{usd(p)}</td><td>{usd(q*p)}</td></tr>'
  tot.append(t);tables.append(s+'</table>')
 for k,n,p in [('https://www.leespring.com/faq','Lee handling under $40',20),(U['t2'],'NKK shipping',24.99)]:w.writerow(['Charges',n,1,p,p,k])
def page(title,s):
 pages.append(f'<section><header>MARC　 /　 P2　　 •　　 RIGHT MODULE <b>BENCH GUIDE　　 {len(pages)+1:02}</b></header><h1>{title}</h1>{s}</section>')
mech=sum(tot[:2]);parts=sum(tot[:3]);allin=sum(tot)+4499
print(tot,mech,parts,parts+4499,allin)
page('First wheel build',f'''<p>One powered front wheel, one free rear wheel and one servo rocker. Build with the suspension locked first. Add springs once both actuators pass separate tests.</p>
{img('../outside.png')}
<h2>New York • USD planning estimate</h2>
<div>Mechanical order including springs <b>{usd(mech)}</b><br>With controller, cutoff and 12 V supply <b>{usd(parts)}</b><br>With Lee handling and NKK shipping <b>{usd(parts+4499)}</b><br>With all listed bench supplies and both spools <b>{usd(allin)}</b></div>
<p>These totals build on each other. Allow extra for tax, other freight, fixture, tools and local consumables. Prices and availability can change. The $400 goal covers the whole robot excluding the phone. This prototype alone cannot establish the full cost.</p>
<aside>Engineering prototype • CAD checked only. No slicing, physical fit or load tests yet. Start with page 6. Read pages 7–10 before coupling the servo.</aside>''')
notes=['''<h2>Confirm before ordering</h2>Check for the nominal 19.2 mm round horn, center screw and matching lead in the 12 V kit. The 7.4 V variant is incompatible with this wiring. If missing, confirm the connector before buying a <a href="'''+U['cable']+'''">5264 three-pin lead pack ($1.99)</a>. This extra is excluded.
<aside>Lee adds <a href="https://www.leespring.com/faq">$20 handling below $40</a>, plus freight. Two springs cost $36.08 before freight. Five cost $40.20 with qualifying continental US stock shipping. That covers both sides plus a spare. The checklist assumes two.</aside>
<p>For an initial rigid test, defer both springs and the fee. Use the printed locks. Keep the extra hub and tube stock for the second side.</p>''',
'''<h2>Order by Bolt Depot number</h2>Prices are per piece. Use coarse metric threads except for the four imperial hub screws. Verify the 90° guide head fits Ø5.6 mm and bridge buttons fit Ø5.7 × 1.65 mm.
<aside>* Check horn thread and depth, case holes and keeper pilots before purchasing these lengths. The fixture bolts assume a roughly 4–5 mm bracket. Account for the 6 mm top, both washers and full locknut engagement. Adjust length to suit.</aside>''',
'''<h2>Plan two independent DC feeds</h2>The 5 V wheel supply is on page 5. For the servo, route the 12 V brick through the female jack, cutoff and male plug. Confirm polarity and ≥3 A ratings throughout. Use rated alternatives if any rating is unknown.
<aside>The <a href="'''+U['t2']+'''">NKK marketplace listing</a> adds $24.99 shipping. Look locally for the same maintained two-pole switch rated 4 A at 30 V DC or better. Check that OFF opens both circuits. The momentary button is separate.</aside>
<p>Bench only. Leave the phone, battery and robot power distribution out of this test. Verify the <a href="https://docs.waveshare.com/ST3215_Servo">servo specifications</a> and <a href="https://www.pololu.com/product/2130">driver pinout</a> before wiring.</p>''',
'''<h2>Gather locally • excluded from totals</h2>
<p>□ Rigid overhead bracket with 41 × 15 mm mounting pattern, bench clamps, independent rocker support, clear guard and eye protection.</p>
<p>□ Calipers, fine saw, square cutting guide, deburring tools, fine abrasive, small press or vise with race supports, Phillips drivers, metric hex keys and nut tools, M2 tap if appropriate.</p>
<p>□ Multimeter, insulated bench leads, stripped-wire tools, solder and iron, M3 insert tip, heat shrink, cable ties, insulated mounts and a switch enclosure. Check all connectors and USB ports before purchase.</p>
<aside>Borrow a current-limited supply if possible. Check both full-spool prices against your stock. The shopping list charges full rolls even though one module uses only a fraction.</aside>''']
for i in range(4):page(titles[i],'<div>Listed subtotal <b>'+usd(tot[i])+'</b></div>'+tables[i]+notes[i])
page('Bambu • print in five stages','''<p>Open each 3MF as separate objects in Bambu Studio. Select your actual H3C profile, plate and 0.4 mm nozzle. Keep millimeters and 100% scale. If prompted, keep parts independent. Use kit/ only for individual reprints. These files contain geometry only.</p>
<h2>A　 PETG • 4 pieces • print first</h2>
Start with 0.16 mm layers, four walls and 35% infill for A–D. Use the filament maker’s profile. Preview pockets, shoulders and all thin rings. Keep bores upright where possible, broad faces flat and support scars off mating surfaces. Remove brims and supports before measuring.
<p>□ <strong>fit</strong>　Try a 624ZZ in the Ø13.05 / 13.15 / 13.25 seats from left to right with the hex on the right. Target 13.15 with secure seating and free rotation. Try the M3 nut and Ø4.30 bore.</p>
<p>□ <strong>horn_check</strong>　Match the 20 mm gauge to the actual round horn. Verify four holes on a 14 mm circle and 6.7 mm center clearance.</p>
<p>□ <strong>insert_check</strong>　Test Ø3.96 / 4.08 / 4.20 pilots in ascending X. Bridge pilot is 4.08 × 5 deep. Proposed inserts are 4 mm long, shorter than the original 5 mm target. Follow supplier guidance, heat-set flush and let cool. Reject splitting, spin or pullout.</p>
<p>□ <strong>disc</strong>　Keep this working part. Check hub pattern, recessed nuts and screw depth. Change local fits and reprint failed gauges before proceeding. Preserve bolt spacing.</p>
<h2>B–E　 Remaining plates</h2>
<p><strong>B · Integration / 5</strong>　P2_top, P2_bridge, 11_boss, 12_backer and optional P2_cover. Inspect the 1 mm backer closely.</p>
<p><strong>C · Suspension / 13</strong>　carrier_R, keeper_R, bench_bottom and two each of stop, lower, nut_spacer, lock_top and lock_bottom. Sort by length before assembly.</p>
<p><strong>D · Drive / 5</strong>　01_inner, 02_outer, 04_core, 06_rear and one rear_collar.</p>
<p><strong>E · TPU / 1</strong>　05_TPU front tread only. Try dry 95A TPU, external spool, matching flexible profile and 0.20 mm layers. Check grip on the keyed core.</p>''')
page('Prepare the drive arm',f'''<img class="small" {img('../open.png')[5:]}
<h2>01　 Cut the brass • lengths in mm</h2>
<div>Ø4 tube　 Guides 2 × 39.70　 |　 Front 1 × 10.85　 |　 Rear 1 × 30.80<br>Ø5 tube　 Face spacers 3 × 2.00　 |　 Rear inner spacer 1 × 9.00</div>
<p>Test Ø4 stock through each bearing and over an M3 screw first. Square and deburr each cut. The Ø5 tube must slide over Ø4. Adjust sleeves just below clamp faces. Match the 9 mm spacer to the actual rear inner-race gap. Spacers must clear shields.</p>
<h2>02　 Bridge and motor • power disconnected</h2>
<p>Set four tested inserts flush, one at each end of both bridge passages. Fasten the bridge from the chassis side through 01 with two M3 × 6 buttons. Check recesses and engagement. Reserve both M3 × 8 for 02.</p>
<p>Seat the motor from behind 01. Insert two M1.6 × 3 screws from the wheel side. Check heads fit Ø3.4 × 1.42 and verify the nominal 1 mm engagement without bottoming. Route the encoder cable clear of the rocker.</p>
<h2>03　 Hub, disc and tire</h2>
<p>Leave roughly 1.5 mm from plate face to hub back. Tighten the set screw on the shaft flat without gearbox thrust. Mark across hub and shaft. Put four M3 nuts in the disc pockets facing the motor. Hold the hub and fit four #2-56 screws from outside. Check for wobble and bottoming. Pull the TPU over the keyed core and fasten it to the disc with four M3 × 14 socket screws. Recess and mark the heads.</p>''')
page('Close the wheel module','''<h2>04　 Support the pivot</h2>
<p>Press the 6804 into carrier_R from outside by the outer race. Mock up the servo and connector clearance. Verify the actual two case holes and M2 × 5 usable depth. Fit both case screws before the keeper. Check the five Ø1.7 pilots on scrap, tap if appropriate and measure depth before fitting the five flush M2 × 6 keeper screws. Stop if tips interfere or the case can shift.</p>
<aside>Pause here for the uncoupled servo test on pages 9–10. Record neutral and check the horn center screw. Disconnect power again before fitting the arm.</aside>
<h2>05　 Couple at neutral</h2>
<p>Index the round horn for level wheels. Check its center fastener and 3 mm nominal stand-off. Place the 1 mm backer between horn and inner race. Fit the boss through the inner race from outside, flange against 01. Confirm the seal stays clear and the stack closes without axial preload. Pass four M2 × 14 through 01, boss and backer into the horn. Verify thread and grip first, only 2.1 mm nominal engagement. Never lever the servo to test travel.</p>
<h2>06　 Front support on 02</h2>
<div>From inside　 M3 × 16 head → 624ZZ → 2 mm spacer → 02 → M3 locknut</div>
<p>Run the 10.85 sleeve through bearing, spacer and plate. Hold the screw while tightening. Verify free outer race rotation and thread beyond the nylon. Trial-fit the bearing in the core. Support the outer race when seating. Check bolt head clearance.</p>
<h2>07　 Rear idler and closure</h2>
<div>From outside　 M3 × 40 → 02 → 2 mm → 624ZZ → 9 mm → 624ZZ → 2 mm → 01 → printed 4 mm collar → M3 locknut</div>
<p>Seat the bearings in 06 with the inner spacer between them. Align the stack on the 30.80 sleeve and engage the front bearing as 02 closes. Fit the rear bolt and the two M3 × 8 outer bridge buttons. Verify thread beyond nylon, free rear spin and no front bolt rub. Avoid back-driving the gearbox.</p>
<aside>Strain-relieve both cables with slack for pitch and slide. Leave the cover off during tests. It has only 0.5 mm nominal bolt clearance and lacks a latch.</aside>''')
page('Wire the guarded fixture',img('wiring.svg')+'''<h2>08　 Lock both guides before testing the assembly</h2>
<p>Per Ø4 guide, stack top → 17.6 mm lock → carrier land → 3.6 mm lock → bottom. Seat both ends in the 0.6 mm sockets. Pass M3 × 50 flat screws from above through the tubes and bottom, then fit 2 mm nut spacers and plain nuts. Omit springs and travel stops. Bolt the top to a rigid overhead fixture with four M4 bolts, washers on both sides and locknuts. Suspend wheels clear, support the arm independently and guard moving parts.</p>
<h2>09　 Meter checks • actuators disconnected</h2>
<p>Wire unpowered. Use independent poles on the maintained switch for the two positive feeds. Verify continuity in ON and isolation in OFF. Check each output voltage and polarity before plugging in. Disconnect again to change wiring. Use the adapter’s B jumper. Keep the switch reachable. D12 is software only. Torque loss can drop the arm.</p>''')
page('Commission one axis at a time','''<p>Extract Marc-Benchmark.zip. Follow Electrical.md for the full commands and firmware. Use this sequence instead of the older manual P1 motor test. Never handle a powered mechanism.</p>
<h2>10　 Controller setup</h2>
<p>Keep actuator power off. Install <a href="https://circuitpython.org/board/adafruit_feather_esp32s3_4mbflash_2mbpsram/">CircuitPython for Feather #5477</a>. Back up CIRCUITPY and copy the three files inside feather/ to its root. Eject, power-cycle and check startup. In the extracted folder run the following.</p>
<pre>python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python marc.py ports</pre>
<p>Identify the Feather data port and adapter separately. Use inspect to confirm IDLE and D12 press/release. Keep hands outside the guard. Stop immediately at the physical cutoff for unexpected movement, communications loss, binding, heat or slip.</p>
<h2>11　 Uncoupled servo • before step 05</h2>
<p>Secure the servo alone. Wheel rail disconnected. Verify 12 V model, ID 1, position mode and 1 Mbps. Inspect and request torque off. Record actual neutral ticks, never assume 2048. Follow Electrical.md for the first uncoupled nod. Stop if it jumps at power-up. Disconnect, return to step 05 and complete the fixture.</p>
<h2>12　 Locked tests • wheels airborne</h2>
<p>□ Servo disconnected, rocker mechanically restrained. Set wheel supply to 5.0 V with initial 0.15 A limit. Run wheel once using D12 when prompted. Stop at limiting or absent motion. Check encoder sign and hardware marks.</p>
<p>□ Disconnect wheel rail. Support the rocker without blocking pitch. Confirm neutral within four ticks, then run nod. Inspect clearance, fasteners and neutral return. Only after both tests pass, try peek with both rails, then the small benchmark giggle. Inspect between runs.</p>
<h2>13　 Convert to springs with power removed</h2>
<p>Support and capture the plates. Remove both locks per guide. Fit a spring above each land around a 15.4 mm stop and a 1.4 mm lower ring below. Reassemble under controlled compression. Check smooth return under dummy load and no coil bind. Repeat isolated checks before combined tests. Keep off the floor.</p>
<div>Neutral ______ ticks　 Peak supply ______ A　 Return error ______ ticks<br>Record actual results in the benchmark hardware templates. Demo logs are synthetic.</div>''')
exec(P('illustrated.py').read_text())
P('Marc-Build.html').write_text('''<!doctype html><meta charset=utf-8><title>Marc P2 • Right module</title><style>
@page{size:letter;margin:0}*{box-sizing:border-box}body{margin:0;background:#dedfde;color:#183339;font:15px/1.34 Helvetica,Arial}section{width:816px;min-height:1055px;margin:18px auto;background:white;padding:40px 46px;break-after:page}section:last-of-type{break-after:auto}header{letter-spacing:2px;color:#027069;font:bold 13px Helvetica;border-bottom:2px solid;padding-bottom:12px}b{float:right}h1{font-size:38px;letter-spacing:-1px;margin:18px 0}h2{font-size:20px;margin:18px 0 7px;color:#026960}p{margin:11px 0}img{display:block;width:100%;max-height:390px;object-fit:contain}img.small{height:275px}section:nth-of-type(14) img{max-height:515px}aside,div,pre{padding:12px 15px;background:#e9f5f2;margin:12px 0;border-radius:6px}aside{background:#fff0d9;border-left:5px solid #e59027}table{border-collapse:collapse;width:100%;font-size:14px}td,th{text-align:right;border-bottom:1px solid #cfdddb;padding:6px 4px}td:nth-child(2),th:nth-child(2){text-align:left}a{color:#006a70;text-underline-offset:2px}nav{position:sticky;top:0;background:#14373a;color:white;padding:14px;text-align:center}input{accent-color:teal}tr:has(:checked){opacity:.45}pre{font-size:14px}@media print{nav{display:none}section{margin:0;min-height:0}body{background:white;print-color-adjust:exact}tr:has(:checked){opacity:1}}
main{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin:18px 0}article,figure{background:#f1f5f5;text-align:center;padding:10px;border-radius:10px;font-size:14px}article img{height:135px;margin-bottom:6px}figure{margin:10px 0}figure img{height:188px}figcaption{font-weight:bold;color:#155a55}section:nth-of-type(11) figure img{height:320px}section:nth-of-type(12) figure img{height:156px}section:nth-of-type(10) figure img{height:133px}</style><nav>Check “Have” to skip owned items　 •　 Remaining with listed fees　<strong id="out"></strong>　<button onclick="window.print()">Print</button> <button onclick="resetAll()">Reset</button></nav>'''+''.join(pages)+'''<script>
const boxes=[...document.querySelectorAll('input')];
function update(){let v=boxes.reduce((a,x)=>a+(x.checked?0:+x.value),0);
if(!document.getElementById('spring').checked)v+=2000;
if(!document.getElementById('t2').checked)v+=2499;
document.getElementById('out').textContent='$'+(v/100).toFixed(2);
try{localStorage.marcP2cart=JSON.stringify(boxes.filter(x=>x.checked).map(x=>x.id))}catch{}}
function resetAll(){boxes.forEach(x=>x.checked=false);update()}
try{let ids=JSON.parse(localStorage.marcP2cart||'[]');boxes.forEach(x=>x.checked=ids.includes(x.id))}catch{}
document.onchange=update;update()</script>''')
