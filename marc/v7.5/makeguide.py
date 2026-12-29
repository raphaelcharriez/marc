from pathlib import Path
import csv,json,html
def read(p):return list(csv.DictReader(open(p,encoding='utf-8-sig')))
stock=read('Shopping.csv'); parts=read('Print.csv'); masses=read('analysis/components.csv')
h="""<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Marc 7.5 • Workshop manual</title>
<style>
*{box-sizing:border-box}body{max-width:1080px;margin:auto;padding:2%;background:#edece6;color:#203737;font:16px/1.48 system-ui}section{margin:18px 0;padding:4%;background:white;border-radius:18px;scroll-margin-top:74px}h1,h2,h3{line-height:1.15;letter-spacing:-.03em}h1{font-size:36px}h2{font-size:29px}small,a,b{color:#08645b}nav{position:sticky;top:0;z-index:2;background:#193b39;padding:14px;border-radius:12px;display:flex;gap:18px;overflow:auto}nav a{color:white}main{display:grid;grid-template-columns:1fr 1fr;align-items:center;gap:20px}img,svg{width:100%;border-radius:14px}article,aside{padding:16px;border-radius:12px;background:#e4f3ee;margin:12px 0}aside{background:#fff0d6}table{border-collapse:collapse;width:100%;font-size:14px}th,td{padding:7px;text-align:left;border-bottom:1px solid #d7dfdd}div{overflow:auto}input,select{font:inherit;max-width:98px;border:1px solid #b3c4c2;padding:5px;border-radius:5px;accent-color:#177a6c}label{display:inline-block;margin:4px}summary{cursor:pointer;font-weight:bold;padding:12px}strong{font-size:22px}li{margin:9px 0}a{overflow-wrap:anywhere}pre{white-space:pre-wrap;font-size:14px}@media(max-width:700px){main{display:block}body{font-size:15px}}@media print{nav{display:none}section{break-before:page;padding:0}body{font-size:11pt}tr{break-inside:avoid}details>*{display:block}img{max-height:330px;object-fit:contain}}
</style><nav><a href="#start">Marc</a><a href="#print">Print</a><a href="#cart">Shop</a><a href="#power">Power</a><a href="#cg">Balance</a><a href="#spring">Springs</a><a href="#assembly">Assembly</a></nav>
<section id=start><small>V7.5　 /　 MECHANICAL PROTOTYPE</small><h1>Marc • workshop manual</h1>
<main><img src="Ivory.png"><figure><h2>Start on the bench</h2>Use the printed locks, dummy pack and phone surrogate. First print the joint and bore coupons on plates 01–04. Test the extra regulator envelope with 07 before buying mobile hardware.<aside>Battery operation is on hold. The second regulator is a fit model. Fuse ratings, per-cell shutdown, physical isolation and thermal performance require bench evidence.</aside></figure></main>
<a href="Marc-V7.5.blend">Blender assembly</a>　<a href="Shopping.csv">BOM</a>　<a href="Print.csv">Print manifest</a>　<a href="analysis/bench.csv">Inspection log</a>
</section>
<section id=print><small>01　/　 BAMB U STUDIO</small><h2>One print set</h2>
<p>32 geometry plates and 84 separate STL files. Pick one format. Start at 100% in mm as separate objects. Select the actual printer, plate and 0.4 mm nozzle. For PETG try 0.16 mm layers, four walls and 35% infill. Dry TPU 95A, use the correct flexible profile and review the feed path. Use translucent PETG for the ears. Review supports inside the hood sleeves, nut traps, wire channels, screw seats and body overhangs. None is pre-sliced.</p>
<article>63 common printed pieces plus eight locks <b>or</b> eight spring seats/stops. Each configuration uses 71 installed pieces before optional tuning rings. Omit unused parts in the slicer on 10, 18 and 20. Quantities below are already on each plate. Skip duplicate gauges if already checked.</article>
<p>Plate 13 retains the deck and two posts. It replaces the mixed V7.2 structure plate. Use only 10 for rails and tray, 11 for the body and 12 for the rear carrier and hood. Keep the P2 bench top out of the robot.</p>
<div><table><tr><th>Plate</th><th>Material</th><th>Contents • individual reprints</th></tr>""".replace('BAMB U','BAMBU')
for n in dict.fromkeys(r['Plate'] for r in parts):
 rows=[i for i in parts if i['Plate']==n]
 s=' · '.join(f"""<a href="kit/{i['STL']}.stl">{i['STL']}</a> ×{i['Qty']}"""+(' ('+i['Use']+')' if i['Use']!='Installed' else '') for i in rows)
 h+=f"""<tr><td><a href="plates/{n}">{n[:-4]}</a></td><td>{rows[0]['Material']}</td><td>{s}</td></tr>"""
h+='''</table></div><a href="analysis/trace.csv">Part-to-assembly volume audit</a></section>
<section id=cart><small>02　/　 PROCUREMENT</small><h2>Shopping list</h2>
<p>Core is the tethered prototype. Springs, IMU and mobile items are separable. The complete configuration costs $432.40 before tax, freight and mandatory unpriced items. Workshop tools and S23 are outside the robot target. Adjust allowances and check checkout prices. The Lee line includes a fifth spare to clear the supplier’s <a href="https://www.leespring.com/faq">small-order threshold</a>. Leave it unchecked when using solid locks.</p>
<button onclick="preset(0)">Bench</button> <button onclick="preset(1)">Bench + springs</button> <button onclick="preset(2)">Mobile estimate</button>
<label>Tax % <input id=tax type=number value=8.875 step=.001 min=0></label><label>Freight $ <input id=ship type=number value=20 min=0></label><label>Extras $ <input id=extra type=number value=0 min=0></label>
<article id=price></article><aside>NYC tax is illustrative. Zero-price fields are unresolved costs. Workshop equipment can be added for a cash-flow estimate. Prices use project quotes and planning estimates, not current checkout guarantees. Edits last for this session.</aside>
<div><table><thead><tr><th>Buy</th><th>Stage</th><th>Part</th><th>Qty</th><th>$/unit</th><th>Notes</th></tr></thead><tbody id=items>'''
for r in stock:
 g,n,q,c,t,u,notes=r.values()
 n=html.escape(n);item=f'<a href="{html.escape(u)}">{n}</a>' if u else n
 h+=f'<tr data-g="{g}"><td><input type=checkbox></td><td>{g}</td><td>{item}</td><td>{q}</td><td><input type=number min=0 step=.01 value="{c}" placeholder="TBD"></td><td>{notes}</td></tr>'
h+='''</tbody></table></div></section>
<section id=power><small>03　/　 POWER ARCHITECTURE</small><h2>Isolated bench first</h2>
<main><img src="Power.png"><figure>Orange marks the <a href="https://www.hobbywing.com/en/index.php/products/ubec-10a-car79">30603003 servo converter</a>. Its 45 × 20 × 16.2 mm body clears the hood by 0.65 mm and the other regulator by 0.65 mm. This lacks space for a proven mount or cooling path. Keep both converters outside the enclosure during bench tests.</figure></main>
<article><b>Guarded bench • one branch or one actuator at a time</b>
<pre>Korad KA3005P • 11.1 V, output disabled for wiring
  ↓ accessible maintained DC cutoff on positive
  ↓ protected distribution, common return
  ├─ 30603003 at 8.4 V → adapter A + standard ST3215
  └─ 30607000 at 5 V → DRV8833, neck, buffered LEDs
Mac USB → Feather S3 • separate logic supply</pre></article>
<ol><li>Secure and support the chassis and rocker with wheels clear. Keep the battery absent. Use a guard. Confirm polarity, insulation and fuse coordination first. Use the <a href="https://www.digikey.com/en/products/detail/nkk-switches/M2021SS1W01/27520463">4 A DC bench switch</a> on the limited external feed only. Keep the input limit at or below 3 A for this fixture and below any lower component rating. This is a ceiling, not the first setting. Never parallel switch poles to raise current capacity.</li>
<li>Set the two converter jumpers with power off. Start unloaded with a low current limit, check rails by meter and check the physical cutoff. Verify no USB backfeed. Test each rail under dummy load, one at a time. Stop on unexpected limiting. Do not rely on a converter input limit to cap winding current. For the first wheel test retain the direct 5 V, 0.15 A limited bench supply procedure, bypassing the UBEC with every other actuator unplugged.</li>
<li>Only the <a href="https://docs.waveshare.com/ST3215_Servo">standard 12 V servo</a> is modeled. Its published 6–12.6 V range includes 8.4 V. The <a href="https://docs.waveshare.com/Bus_Servo_Adapter_A">adapter notes</a> allow lower voltage input. Measure torque and telemetry at 8.4 V. The earlier 9 V software gate rejects this rail. Keep that interlock intact pending a separate validated controller revision. Do not run legacy armed routines. The 7.4 V servo variant is incompatible.</li>
<li>Use the external USB adapter for isolated servo inspection. Verify UART levels before migrating to the Feather. Use a common signal reference, one power source per rail, rated parallel branches and independent return conductors. Never supply traction voltage to the Feather. Power the S23 separately. Never connect a powered USB port and an external 5 V injection simultaneously.</li></ol>
<h3>Mobile hold points</h3><pre>3S XT30 → DC fuse close to source → physical isolation
→ automatic cell protection → HP normal switch
→ separately protected 8.4 V and 5 V branches</pre>
<p>The full 3S pack already reaches the servo ceiling. Do not connect it directly. A buck converter may not sink reverse energy. Scope maximum voltage, startup and braking at the load with current-limited tests. Require a verified transient solution, acceptable rail sag, branch heating, stall response and a closed-hood thermal test. The 10 A converter rating is not a fuse choice.</p>
<p>At the conservative 5.4 A servo screening load and 5 A on the other branch, 90% efficiency assumed at 10.5 V implies about 7.45 A input. Neither the 3 A bench path nor a single Korad can validate that combined case. Capture actual peaks and inrush. Select DC fuses for interruption capacity, conductor and connector ratings and time-current response using the <a href="https://www.littelfuse.com/assetdocs/fuseology-selection-guide?assetguid=e0a12d55-c89a-4e06-94e0-9fe3281f889f">fuse selection guide</a>.</p>
<aside>The <a href="https://www.pololu.com/product/2813">HP switch</a> is normal control only. The alarm is not automatic protection. Do not enable the pack without independent accessible isolation, verified per-cell shutdown, open-sense fault handling and manual restart. Simulate low cells before connecting a pack. No final disconnect, trip module or fuse rating has been verified. Support the body for loss of torque.</aside>
<p>Remove the pack for supervised charging. Match the actual label, polarity and balance plug. Use the <a href="https://www.toolkitrc.com/m4-pocket/">M4 Pocket</a> in standard 3S LiPo balance mode, 4.20 V per cell, 0.5 A only if permitted by the <a href="https://genstattu.com/content/instock/Lipo-Manual.pdf">pack instructions</a>. Never charge in the robot or leave it unattended. Keep clear of combustibles.</p></section>'''
h+='''<section id=cg><small>04　/　 MASS PROPERTIES</small><h2>Where the weight lands</h2>
<p>Full mobile study with phone, pack, springs, second converter and allowances. CAD origin at axle height. Positive X points back, positive Y right. The front axle is at −18 mm and the rear at +93 mm. The wheel radius is 34 mm.</p>
<svg viewBox="0 0 650 270" aria-label="Side view center of gravity"><rect width="650" height="270" fill="#f0f3ee"/><path d="M50 228H600" stroke="#71908a" stroke-width="2"/><g fill="#344440"><circle cx="155" cy="153.2" r="74.8"/><circle cx="399.2" cy="153.2" r="74.8"/></g><rect x="114" y="118" width="328" height="68" rx="32" fill="#c1d2c7"/><path d="M155 153H399" stroke="#758880" stroke-dasharray="4 4"/><g id=marker><circle r="13" fill="#da6e20"/><path d="M-20 0H20 M0 -20V20" stroke="#412808"/><text x="23" y="5" font-size="15">CG</text></g><g font-size="15" text-anchor="middle" fill="#234"><text x="155" y="252" id=front></text><text x="399" y="252" id=rear></text></g></svg>
<article id=mass></article>
<label>Print mass % <input id=scale type=number min=30 max=180 step=1 value=100></label><button onclick="resetMass()">Reset weights</button>
<details><summary>Replace estimates with grams from Bambu Studio or a scale</summary><div><table><thead><tr><th>Component</th><th>Group</th><th>Above spring</th><th>g</th><th>X / Y / Z mm</th></tr></thead><tbody id=weights>'''
for r in masses:
 n,g,s,m,x,y,z,_,_=r.values()
 h+=f'<tr data-s="{s}" data-print="{int(g=="Print")}" data-x="{x}" data-y="{y}" data-z="{z}"><td>{n}</td><td>{g}</td><td>{s}</td><td><input type=number min=0 step=.001 value="{m}"></td><td>{x} / {y} / {z}</td></tr>'
h+='''</tbody></table></div></details>
<p>Masses use signed-tetrahedron mesh centroids, approximate envelopes and per-item assumptions. Print mass uses solid PETG 1.26 g/cm³ or TPU 1.20, with a 1.2 mm effective skin and 35% core. Approximate material fraction = 0.35 + 0.65 × min(1, 1.2 × surface area / volume) in mm. Print scaling affects every printed item, including manual entries. Set 100% before entering slicer values. Supports do not ride on the robot. Each spring contributes half its estimated mass to the sprung group.</p>
<p>Examples include the <a href="https://image-us.samsung.com/SamsungUS/samsungbusiness/mobile/phones/galaxy-s/galaxy-s23/hhp-s23-spec-vzw_apr23.pdf">168 g S23</a>, <a href="https://genstattu.com/tattu-3s1p-75c-11-1v-650mah-lipo-battery-pack-with-xt30-plug.html">59 g pack</a> and <a href="https://www.pololu.com/product/5142/specs">11 g drive motors</a>. Servo, fastener, cable and protection weights include estimates. <a href="analysis/components.csv">Mass ledger</a></p>
<p>Weigh front and rear pairs separately with all tire contact points at the same height and no tether pulling. X from front = 111 × rear reading / total. Repeat left and right for lateral offset using 168 mm track. This does not measure height. Use a level, supported chassis with a centered head and actual ballast. A shifted head or missing electronics changes the result.</p></section>
<section id=spring><small>05　/　 SUSPENSION</small><h2>Center the suspension travel</h2>
<label>Sprung grams override <input id=override type=number min=0 placeholder="From CG"></label>
<label>Rate N/mm each <input id=k type=number min=.01 step=.001 value=.516></label>
<label>Free length mm <input id=free type=number step=.01 value=21></label>
<label>Shim mm <select id=shim><option>0</option><option>0.4</option><option>0.8</option><option selected>1.2</option><option>1.6</option></select></label>
<article id=ride></article><div><table><thead><tr><th>Shim</th><th>Drop from neutral</th><th>Bump left</th><th>Droop left</th></tr></thead><tbody id=choices></tbody></table></div>
<p>Four parallel <a href="https://www.leespring.com/product/compression-spring-lcm055d08s-stainless-steel">LCM055D08S</a> springs. Ride drop = sprung kg × 9.80665 / (4 × rate) − (free length − 17.6 + shim). Positive means the body moves down. Travel limits are ±2.2 mm. Negative remaining travel indicates a stop. Frequency is the undamped common vertical mode only. Shims increase preload without changing rate.</p>
<aside>The spring pair centers are at X 5 and 50 mm. Their midpoint is 27.5 mm. The sprung CG is much farther forward. The guide structure must react the resulting pitch moment. Equal spring force assumes constrained parallel translation. Do not infer four independent corner loads. Stiction can dominate this small travel.</aside>
<ol><li>Build with locks first. Weigh the complete body above the sliders including phone ballast and the actual supply setup. Exclude the servos on the sliding carriers, wheel arms and tires. Replace the override field with that weight.</li>
<li>Measure all four springs individually. At two working lengths record force in newtons. Rate = force change / length change. Match springs by free length and rate. Weigh all four unsprung modules as two complete side assemblies if using subtraction.</li>
<li>With power removed and plates captured, remove both lock pieces per guide. Install the 15.4 mm stop inside the spring and the 1.4 mm lower ring below the carrier land. First check unshimmed under gradually applied inert ballast. Each optional shim sits around the stop under the upper deck, bearing on the spring only. Do not shorten the stop or stack sets. Choose one plate of four, use 0.2 mm layers and measure actual thickness. Bore 6.2 mm, OD 9.3 mm.</li>
<li>For the nominal payload trial 1.2 mm. Measure from the underside of the deck to the top of each carrier spring land, including the shim. Target 17.6 mm. If the gap is 17.2, add 0.4 to the current shim. If 18.0, subtract 0.4. Keep each location clear of both stops. Check five settling cycles approaching from each direction. Reject binding, tilt, coil rub or inconsistent return. Fix friction and mass placement before compensating with preload.</li></ol>
<a href="analysis/spring.csv">±20% print mass and spring sensitivity study</a> • The scenarios are design bounds, not measured confidence intervals.</section>
<section id=assembly><h2>Assembly sequence</h2><main><img src="Lock.png"><figure><b>1　Build the frame</b><p>Use the new rails, deck and posts. Install the tray nuts from above. Use four M2.5 × 8 flat screws from below. Test with a dummy. Guard against loose nuts. Test the 6805 bearing on its coupon, then fit the spindle, shim, bearing, flared collar and fork stop. Verify axial capture before loading.</p></figure></main>
<main><figure><b>2　Make the right side first</b><p>Use 17, 18 and 21 plus tire, rear wheel and trim. Fit four bridge inserts, mount the bridge to the inner plate with M3 × 6 and fix the motor with M1.6 screws. Secure the hub on the flat, then the disc with #2-56 and the treaded core with M3 × 14. Fit the pivot bearing and case before the keeper. Check horn threads, index and cable exit before coupling. Mirror only after the right side passes.</p></figure><img src="Hub.png"></main>
<p>Per pod cut Ø4 brass guides 2 × 39.70 and axle sleeves 10.85 and 30.80 mm. Cut Ø5 spacers 3 × 2 and 1 × 9 mm. Adjust to actual inner races, deburr and check free rotation. Front support from inside uses M3 × 16, 624ZZ, 2 mm spacer, outer plate and locknut. Rear from outside uses M3 × 40, outer plate, 2 mm spacer, 624ZZ, 9 mm spacer, 624ZZ, 2 mm spacer, inner plate, collar and locknut. Use the corresponding sleeves. Close bridge with M3 × 8. Install M3 × 50 guides flush with the deck. Fit lock sets first. Leave loose trim and panels off moving tests.</p>
<main><img src="Service.png"><figure><b>3　Rear service bay</b><p>Fit the TPU flange inboard. Use two M3 × 8 carrier screws and four M3 × 35 hood screws after testing tapped bosses. Check the switch and inert blocks first. Keep the orange gauge external if the hood cannot close freely. Keep thermal and strain relief space. The two regulators are not approved for stacking.</p></figure></main>
<main><figure><b>4　Harness and head</b><p>Run flexible mock leads through the sleeve and verify slack at both extremes. Keep clear of the guides. Mount the ear shoes and diffusers. Check the screen mask, padded bridges and phone dummy before closing the back with four M2.5 × 14 screws and flexible plugs. Confirm service access and balance again after any hardware change.</p></figure><img src="Routes.png"></main>
</section>
<script>
const e=id=>document.getElementById(id),v=id=>Math.max(0,+e(id).value||0),fmt=x=>x.toFixed(2),items=[...e('items').rows],weights=[...e('weights').rows]
function preset(level){items.forEach(r=>r.querySelector('input').checked=['Core',...(level?['Springs']:[]),...(level==2?['Mobile','IMU']:[])].includes(r.dataset.g));update()}
function resetMass(){weights.forEach(r=>{let i=r.querySelector('input');i.value=i.defaultValue});e('scale').value=100;e('override').value='';update()}
function update(){
let sub=items.reduce((a,r)=>a+(r.querySelector('input').checked?Math.max(0,+r.querySelectorAll('input')[1].value)*+r.cells[3].innerText:0),0),usd=(sub+v('ship')+v('extra'))*(1+v('tax')/100)
e('price').textContent='Priced items $'+fmt(sub)+'  •  With entered costs $'+fmt(usd)+'  •  '+(usd>400?'Over target $':'Remaining $')+fmt(Math.abs(400-usd))+' before unresolved costs'
let m=0,s=0,x=0,y=0,z=0,xs=0
weights.forEach(r=>{let d=r.dataset,w=Math.max(0,+r.querySelector('input').value)*(+d.print?v('scale')/100:1);m+=w;s+=w*d.s;xs+=w*d.x*d.s;x+=w*d.x;y+=w*d.y;z+=w*d.z})
if(!m||!s||!v('k')){e('mass').textContent='Enter positive mass and rate';e('ride').textContent='';e('choices').innerHTML='';return}
x=x/m+18;y/=m;z=z/m+34;xs/=s
let f=(111-x)/111
e('marker').setAttribute('transform','translate('+(155+x*2.2)+' '+(228-2.2*z)+')')
e('front').textContent='Front '+(100*f).toFixed(1)+'%';e('rear').textContent='Rear '+(100-100*f).toFixed(1)+'%'
e('mass').innerHTML='<strong>'+Math.round(m)+' g total · '+Math.round(s)+' g sprung</strong><br>CG '+fmt(x)+' mm behind front axle · '+fmt(y)+' mm right · '+fmt(z)+' mm above ground at neutral.<br>Axle reactions '+Math.round(m*f)+' g front and '+Math.round(m*(1-f))+' g rear. Sprung CG X '+fmt(xs)+' mm from CAD origin.'
let S=v('override')||s,F=S*.00980665/4,k=v('k'),a=F/k-v('free')+17.6,d=a-v('shim')
e('ride').textContent=fmt(F)+' N each · '+fmt(Math.sqrt(k*4e6/S)/6.2831853)+' Hz ideal · '+fmt(d)+' mm sag · '+(Math.abs(d)>=2.2?'STOP CONTACT':fmt(2.2-d)+' mm compression left')+' · '+fmt(a)+' mm theoretical centering shim'
e('choices').innerHTML=[0,.4,.8,1.2,1.6].map(t=>'<tr><td>'+t+'</td><td>'+fmt(a-t)+'</td><td>'+fmt(2.2-a+t)+'</td><td>'+fmt(2.2+a-t)+'</td></tr>').join('')
}
document.oninput=update;preset(0)
</script>'''
Path('Start.html').write_text(h.replace('Weigh all four unsprung modules as two complete side assemblies','Weigh the unsprung parts as two complete side assemblies'))
