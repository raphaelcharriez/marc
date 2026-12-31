from kit import *
esc=html.escape
doc=['''<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Marc / V9.3 bench book</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#e8eae4;color:#163435;font:16px/1.42 system-ui}section,nav{background:#fffdf7;max-width:840px;margin:22px auto;padding:36px;border-radius:12px}nav{padding:16px;display:flex;gap:18px;flex-wrap:wrap}a{color:#006967}h1{font-size:38px;line-height:1.1;margin:14px 0}header{font: bold 13px monospace;letter-spacing:1px;color:#08716e;border-bottom:2px solid;padding-bottom:10px}img{width:100%;height:306px;object-fit:contain;background:#303030;margin:6px 0;border-radius:8px}aside{padding:13px;background:#ffe5be;border-left:4px solid #dc802c;margin:12px 0}label{display:flex;gap:10px;margin:13px 0}input{accent-color:#08716e;align-self:flex-start;margin-top:5px}label:has(:checked){opacity:.62}table{font-size:13px;width:100%;border-collapse:collapse}td,th{text-align:left;padding:7px 4px;border-bottom:1px solid #c5d5cf;overflow-wrap:anywhere}th{background:#d6ece6}td:first-child{font-weight:bold}small{color:#476061}svg{width:100%;font:15px system-ui}button{cursor:pointer}p{margin:10px 0}
@page{size:letter;margin:.42in} @media print{body{background:white;font-size:14px;print-color-adjust:exact;-webkit-print-color-adjust:exact}nav{display:none}section{margin:0;padding:0;break-before:page;border-radius:0}h1{font-size:32px}td,th{font-size:12px;padding:5px}a{text-decoration:none}label{margin:10px 0}label:has(:checked){opacity:1}}
</style><nav><a href="#build">Build</a><a href="#wires">Wiring</a><a href="#plates">Print queue</a><a href="#buy">Shopping</a><a href="#bolts">Hardware</a><a href="Manual.pdf">PDF</a><button onclick="downloadLog()">Save progress</button></nav>''']
num=0
def page(title,tag,img='',key=''):
 global num
 if num:doc.append('</section>')
 num+=1
 doc.append(f'<section id="{key or num}"><header>MARC / 9.3　 ·　 {tag}　 /　 {num:02}</header><h1>{title}</h1>')
 if img:doc.append(f'<img src="{img}.png" alt="{title}">')
def note(t):doc.append('<aside>'+t+'</aside>')
def para(t):doc.append('<p>'+t+'</p>')
def steps(*s):
 for a in s:doc.append('<label><input type=checkbox><span>'+a+'</span></label>')
def table(h,rows):
 doc.append('<table><tr>'+''.join('<th>'+a+'</th>' for a in h)+'</tr>'+''.join('<tr>'+''.join('<td>'+str(x)+'</td>' for x in r)+'</tr>' for r in rows)+'</table>')
page('Marc, on the bench','S22  /  SINGLE ROCKER','Marc','build')
para('One build path for the V9.2 body, V8.9 interlock and bare Galaxy S22. Start with job 01. Print one job at a time and label a bag with the P numbers in Bambu Studio. Jobs 01–06 are gauges. Jobs 07–10 are experimental interface parts. The remaining jobs depend on fit results.')
note('Build an unpowered fit prototype. Keep the phone and battery substitutes in place until retention is proven. No actuator firmware, live wiring or battery installation is released. The right pivot needs support until the horn joint is validated.')
para('<b>Bring</b> calipers, metric hex and Phillips drivers, a short bit, M2 and M3 taps, deburring tool, insert tool, tape, soft pads, bags, marker, two support blocks and your S22 without its case. Use Parts.csv for exact dimensions. Save progress before leaving the bench.')
para('The exploded views separate modules for visibility. Follow the written installation order. Ear color, face and electronics are concept representations.')
page('Calibrate before committing','01  /  JOBS 01–06')
steps('Open the numbered 3MF as separate objects in millimeters at 100%. Confirm your actual Bambu, nozzle, bed and spool. These are unsliced meshes. Check object count against the queue, then inspect every preview for floating features, closed holes or supports in seats.',
'Start with a 0.4 mm nozzle. Use 0.16 mm layers and four walls for PETG, except solid spacers at 0.10 mm. For PLA trials use five walls and 0.16 mm layers. Use 0.20 mm layers for the 00D frame. Keep the cradle and adapter trials solid. Calibrate TPU separately with the correct feed path.',
'Job 01 • P001–005. After cooling, seat a 623ZZ squarely in the test ring. Pass an M3 through the bearing by hand. Check the nut and washer pockets. Compare the S3 blank and loose rocker dummy with actual equipment when available.',
'Jobs 02–03 • P006–009. Test the M2 and M3 pilots and the 6804 seat. Install the beam key sample with two M3 × 25 screws and nuts. Both shoulders must seat together. Use plain PLA for this non-load fit check if your nozzle is unsuitable for PLA-CF.',
'Jobs 04–05 • P010–012. Measure the inert pack, regulator and S22 gauge. Compare the actual phone, keys, camera island and cable. Gauge envelope is 146 × 71.6 × 11.6 mm. Stop the head branch on any mismatch.',
'Job 06 • P013–014. Check the proposed case and horn patterns. Measure opposite centers, installed horn height, center head and threads independently. Use loose pins. Do not turn case screws.')
note('Stop at the first failed fit. Write measured dimensions in Fit.csv. Change the individual interface after diagnosing the mismatch. Leave global scaling at 100%.')
page('Fit the removable rocker','02  /  JOBS 07–10','Dogs')
steps('P015 tray and P016 underside frame replace the old separate clamps. Trap four plain M3 nuts in the tray. Check that a loose servo dummy rests on the stops without touching nut tops. Mock two narrow wraps through the channels. Keep the top below the shelf.',
'P017 teal hub and P018 orange disc use the 14 mm trial circle and 0.10 mm side gap. Keep lugs and sockets up when printing. Seat by hand. Check the 10 mm stack and mark lug flanks to see whether all four touch in both directions.',
'P019 replaces the deck’s old electronics bridge. P020 is a board gauge. Try a 4.5 × 11 × 2 mm insulating pad with the gauge below the bridge. Keep pads and future solder tails clear of the pack path.')
note('Do not load this joint. The actual C018 horn pattern, 3 mm seated projection and thread engagement remain unconfirmed. The hub has unthreaded gauge holes. Do not force machine screws into them. If P14 fails, stop and measure before printing another variant.')
page('Build matching wheel sides','03  /  JOBS 11–16','Wheel')
steps('Bag left P026–037, P043–047 and P054 separately from right P021–025, P038–042, P048–053. Right is the powered rocker side. Each side has one driven front wheel and one passive rear wheel.',
'Check the insert bore first. Fit four M3 inserts in each P033/P040 bridge. Trial fit the inner and outer rails with two M3 × 6 buttons inboard and two M3 × 8 outboard per side. Check parallelism and remove the outer rails for access.',
'Mount each motor with two M1.6 × 3 screws after checking depth. Seat the 1079 hub set screw on the shaft flat. Fit four #2-56 × 5/16 screws per hub. Prepare the front axle head and 1 mm spacer before closing the core.',
'Join each disc and core with four M3 × 14 and nuts. Seat one TPU tire on each driven wheel. The rear wheels are printed as single pieces. Keep the outer panels off.')
page('Stack the axles','04  /  JOB 11 DETAIL')
para('Read each row from the tub toward the outer face. Use the same order on both sides. Sort the ten PETG rings by cooled height before starting.')
table(['Position','Driven front','Passive rear'],[
['1','M3 × 16 head','M3 nylon locknut'],['2','1 mm P021 or P026','Printed collar P052 or P047'],['3','623ZZ in core','Inner rail'],['4','2 mm P022 or P027','2 mm P023 or P028'],['5','Outer rail','623ZZ'],['6','M3 nylon locknut','11 mm P024 or P029'],['7','','623ZZ'],['8','','2 mm P025 or P030'],['9','','Outer rail'],['10','','M3 × 40 head']])
steps('Install the front bearing from outside. Apply seating force only to the race being fitted. Insert the long rear sleeve before seating the second bearing.',
'Check the nominal captured lengths of 11 mm front and 35 mm rear. Confirm nylon engagement and that the spacers clear the shields.',
'Spin each rear wheel independently. Check for end float, rubbing and roughness. Reopen if the wheel binds when snug. Keep the right outer rail removable until the rocker is accessible.')
note('Use six 623ZZ bearings in total. A threaded shank that sticks in the bearing fails this trial. Never use nut tension to close a visible gap.')
page('Join the beam and tub','05  /  JOBS 17–18','Base')
steps('Use P055 and P056 as a pair. Start with a solid beam and 25% gyroid tub. Inspect supports below beam shoulders and overhangs. Reject bowed pads, cracks or blocked bores. Support the open tub at pivot height.',
'Seat two 6804 bearings from the sides. Fix each keeper P035/P041 with five flush M2 × 6 countersunk screws. Retain the outer race without rubbing the inner race.',
'Left side • Insert P034 from outside, spigot into rail, and P036 against inner race from inside. Trial M3 × 22 from outside with locknut inside. Check free rotation and end play.',
'Right side • Support the rail. Fit P018 inboard and P017 from outside through the bearing. Check diagonal drive holes before the rail covers them. Align the four rail holes with smooth pins. Leave the joint supported and unloaded.',
'Capture two plain nuts in each rail. Lower P055 vertically with keys down. Start all four M3 × 25 before snugging diagonally. Check parallel rails and free rear wheels. Finish beam access before adding the head.')
page('Install the removable deck','06  /  JOBS 19–20','Deck')
steps('Place P015 over existing vents with P016 ribs facing down outside. Start four M3 × 8 pan screws underneath. Check protrusion, slip and floor bow. P005 is only a loose envelope gauge.',
'Seat P010 and P011 in their bays. Fix P058 with two M3 × 10 to its stops and P019 with two low M2 × 8. Add removable pads only if needed on the dummy.',
'Trial P057 with four M3 × 8 socket screws. Mark board outlines and connector access. Route string for each harness before closing. Keep leads off gears, inserts and screw points.',
'Check service access. Park the logic lead before lifting the pack. With the bus unplugged, shelf off, tray screws and frame removed, try sliding the dummy tray inward 6 mm before lifting 41 mm. Support the pivot throughout.')
note('Leave P059 off until the neck spindle is secured from below. The complete powered assembly and its wiring still need clearance checks.')
page('Seat the neck and screen','07  /  JOBS 21–25','Head')
steps('Fit one measured 25 × 35 × 0.50 mm stationary shim below P060 on P059. Use two M2 × 8 from below. Thread the mock neck lead. Close the lid with four M3 × 14 before adding the head.',
'Seat the 6805 and P061 squarely around the spindle. Fit P062 with two low M2 × 6. Support the head independently. SG92R horn and retention remain open. Check the yaw stop and keep P063–064 loose until the ear route is clear.',
'Place P065 face down on a soft mat. Fit P068 with the flare toward the camera. Use thin removable tape away from the opening. Add thin perimeter pads. Set P012 face toward the mask, keys up and USB end at the slot.',
'Looking from the back, put raised P067 over the camera island on the right and flat P066 at the USB end. Use four low M2 × 6. Check for rocking, button contact, port access and lens clearance. Never clamp the phone glass.')
page('Close only after testing','08  /  JOBS 26–29','Marc')
steps('Print P070–071 hollow and open end down. Dry-fit the ear diffusers, shoes and LED placeholders. Check the four M2 × 10 screws and nuts clear the future LEDs.',
'Attach P069 to the collar with four M2 × 8 using a short driver. Fit the bezel from the front with four more M2 × 8 from inside. Check the cable loop before closing P072 with four M2 × 16. Keep P073–076 removable.',
'On blocks, with the drive disconnected and the head supported, test ±8° by hand. Try ±10° only while free. Stop before contact. Check both yaw directions. The ±12° result is a CAD limit with little margin.',
'After axle, hub and harness access checks, fit guards, trim, covers P077/P080 with two M2.5 × 8 per side if engaged, then medallions. Check that covers can come off again.')
note('Before using the actual S22, prove dummy retention and cable access. Rear lenses have clearance but no view through the back. No powered wheel-lift test is included.')
def diagram(rows):
 out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 '+str(len(rows)*58)+'" role="img">']
 for i,(a,b,c) in enumerate(rows):
  y=i*58
  for x,t in enumerate([a,b,c]):
   u=x*247
   if x:out.append(f'<path d="M{u-21} {y+23}h21" stroke="#198885" stroke-width="3"/>')
   out.append(f'<rect x="{u}" y="{y}" width="226" height="46" rx="7" fill="{["#163435","#d7ece7","#ffe5be"][x]}"/><text x="{u+113}" y="{y+28}" font-size="14" text-anchor="middle" fill="{"white" if not x else "#163435"}">{esc(t)}</text>')
 out.append('</svg>');doc.append(''.join(out))
page('Signal routing','09  /  UNPOWERED MOCKUP',key='wires')
diagram([('S22 in head','Wireless event link','ESP32-S3-Zero'),('GPIO 4 / 5','DRV8833 AIN1 / AIN2','AOUT1 / 2 → left motor'),('GPIO 6 / 7','DRV8833 BIN1 / BIN2','BOUT1 / 2 → right motor'),('GPIO 8 / 9','Left encoder A / B','Yellow / white'),('GPIO 10 / 11','Right encoder A / B','Yellow / white'),('GPIO 12 / 13','I²C SDA / SCL','LSM6DSO at 3.3 V'),('GPIO 14','PWM signal','SG92R neck'),('GPIO 15','Buffer to be selected','Ear LED chain trial'),('GPIO 16','Open-drain UART trial','2595 LV ↔ HV ↔ DATA'),('GPIO 2','nFAULT input','10 kΩ pull-up to 3.3 V')])
para('Each row is a proposed connection group. For the Pololu 4763 harness verify pin numbering before relying on colors. Blue is encoder supply, green ground, yellow A, white B, red M1 and black M2. Keep both motor wires on the paired driver outputs.')
note('One internal bus trial only. GPIO16 is both TX and RX. Leave 44 free. The 2595 is a logic translator. Its levels and timing at the C018 factory rate are unverified. No direct ESP32 connection to the servo bus. Leave GPIO1 disconnected.')
page('Power and cable paths','10  /  PLANNING ONLY')
diagram([('Protected pack · TBD','Fuse and disconnect','Distribution · TBD'),('Distribution','Regulated 6 V proposal','DRV8833 motor supply'),('Distribution','Matched rocker supply','C018 power branch'),('Distribution','Matched neck supply','SG92R power branch'),('Distribution','Logic regulator · TBD','ESP32 board input'),('Logic rail','3.3 V if verified','Encoders / IMU / LV'),('External logic source','Verify bus level first','2595 HV reference'),('Matched LED supply','Buffer and bypass · TBD','Ear LED power'),('Signal returns','Common ground reference','Separate motor returns')])
note('Architecture only. No exact pack, charger, fuse rating, regulator sizing, harness or live pinout is approved. Never route servo current through the MCU or translator. Keep 12 V off the driver and translator. The phone uses its own battery.')
steps('Route mock motor leads through the side openings with free loops. Mark left and right. Leave the aperture for each key clear.',
'Route mock neck and LED leads behind the spindle and through the rear opening. Sweep both axes while watching for pinching. Confirm the lid can lift without pulling wires.',
'Check that each lead can be disconnected before lifting the shelf. Keep charging access separate. Record actual lead lengths and connector widths.')
para('Reference pages • <a href="https://www.pololu.com/product/2130">DRV8833</a> · <a href="https://www.pololu.com/product/5142">Motor</a> · <a href="https://www.pololu.com/product/4763">Lead</a> · <a href="https://www.pololu.com/product/2595">Translator</a>')
for start in (0,10,20):
 page('Bambu print queue','11  /  JOBS '+str(start+1)+'–'+str(min(start+10,29)),key='plates' if not start else '')
 para('Each file contains one job. Open the linked geometry in Bambu Studio after extracting the ZIP. Reference numbers match the object list. Tick after checking the cooled parts.')
 for i,c,stage,name,labels in jobs[start:start+10]:
  steps(f'<b>{i:02}　<a href="plates/{name}">{name[3:]}</a></b><br><small>{esc(labels)}</small>')
for phase in ['Fit','Assembly','Electronics','Hold','Stock']:
 page(phase+' list','12  /  SHOPPING',key='buy' if phase=='Fit' else '')
 group=[r for r in shop if r[0]==phase]
 subtotal=sum(float(r[3] or 0) for r in group)
 para(f'Priced lines in this group • <b>${subtotal:.2f}</b>. Historical US estimates. Click item names for listings. Check pack contents, stock, shipping and New York tax before purchase. A dash means unpriced.')
 if phase=='Fit':note('Fit + assembly priced lines $196.80. Including electronics $254.20. Including priced holds $285.68. Optional stock adds $34.97. The full powered build is unpriced. Your $400 cap excludes phone and tools.')
 if phase=='Hold':note('Do not order from this section yet. Confirm the rocker interface and complete the power design first.')
 table(['Item','Qty','USD','Check'],[[f'<a href="{url}">{esc(n)}</a>' if url else esc(n),q,cost or '—',esc(check)] for _,n,q,cost,url,check in group])
for i in range(0,len(joints),14):
 page('Hardware by joint','13  /  ASSEMBLY COUNTS',key='bolts' if not i else '')
 para('Use these installed quantities to check kit coverage. Do not purchase this list twice. Screw lengths are in mm except #2-56.')
 table(['Location','Part','Qty','Check'],joints[i:i+14])
doc.append('''</section><script>
const boxes=[...document.querySelectorAll('input')];boxes.forEach((b,i)=>{try{b.checked=localStorage.getItem('marc93-'+i)==='y'}catch{}b.onchange=()=>{try{localStorage.setItem('marc93-'+i,b.checked?'y':'n')}catch{}}})
function downloadLog(){let a=document.createElement('a');a.href=URL.createObjectURL(new Blob([boxes.map(b=>(b.checked?'[x] ':'[ ] ')+b.parentNode.innerText).join('\\n')],{type:'text/plain'}));a.download='Marc-progress.txt';a.click()}
</script>''')
P('START.html').write_text('\n'.join(doc))
save('Fit',['Part','Description','Nominal XYZ mm','Measured XYZ mm','Pass','Notes'],[[r[0],r[1],' x '.join(map(str,r[4:7])),'','',''] for r in parts])
print(num,len(shop),len(joints))
