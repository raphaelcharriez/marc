import csv,json,struct,zipfile,xml.etree.ElementTree as ET
from pathlib import Path
from html import escape
import numpy as np
from base import M,md,read
d=Path('Office00')
rows=list(csv.DictReader(open('Print.csv')))
with zipfile.ZipFile(next(d.glob('*.3mf'))) as z:
 assert z.testzip()==None
 root=ET.fromstring(z.read('3D/3dmodel.model'))
 assert root.attrib['unit']=='millimeter'
names=[]
with open(d/'Dimensions.csv','w') as f:
 w=csv.writer(f);w.writerow(['Object','X mm','Y mm','Z mm','Other nominal features mm'])
 for o,item in zip(root.findall('.//{*}object'),root.findall('.//{*}item'),strict=True):
  n=o.attrib['name'];names.append(n)
  v=np.array([[float(x.attrib[k]) for k in 'xyz'] for x in o.findall('.//{*}vertex')],dtype='f')
  t=np.array([[int(x.attrib[k]) for k in ('v1','v2','v3')] for x in o.findall('.//{*}triangle')],dtype='I')
  a=M(md.Mesh(v,t));b=read(d/'Parts'/(n+'.stl'))
  assert len(a.decompose())==1 and a.volume()>0 and abs(a.volume()-b.volume())<.01
  r=next(x for x in rows if x['part']==n)
  size=[float(r[k+'_mm']) for k in 'xyz']
  assert np.allclose(np.ptp(v,axis=0),size,atol=.001)
  w.writerow([n,*size,['ID 10.10','ID 3.28','Pocket 35.60 / through 24 / ledge 0.50','Bare-board space only','Case depth 32 / watch projections'][len(names)-1]])
assert len(names)==5
fields=['Run','Date','Printer + tool','Plate','Spool + drying','Settings changed','Time + grams']
dims=[['OD',16],['Bore A',10.1],['Bore B',10.1],['Height',4],['Bearing OD',10],['Bearing width',4],['OD',4.6],['Bore if measurable',3.28],['Height',2],['OD',40],['Pocket A',35.6],['Pocket B',35.6],['Through bore',24],['Height',2],['Pocket depth',1.5],['Washer OD',35],['Washer ID',25],['Washer thickness',.5],['Length',23.5],['Width',18],['Height',6.5],['Length',45.22],['Case depth',32],['Overall depth',37.25],['Height',24.72]]
ranges=[0,6,9,18,21,25]
tests=[
['Measure the outside, then probe the bore on two perpendicular axes above the first-layer lip. Measure the actual 623ZZ and check its thickness.','Lay the ring flat. Seat the bearing squarely with light pressure on the outer race. Check for rocking, whitening and drag. Remove it and compare rotation.','Accept a snug removable fit. Hold plates 08 and 09 on binding or obvious play. This ring has no wheel shoulder.'],
['Measure thickness across the flat faces. Inspect the full circumference under light. The nominal radial wall is only 0.66 mm.','Pass the actual M3 screw through without turning it. Test the same screw separately through the bearing. The printed hole is a clearance hole.','Accept a complete ring that slides freely. Mark a tiny bore unmeasured if caliper tips cannot enter. Hold plate 19 on splitting or drag.'],
['Measure both pocket axes. Bridge the rim with the caliper base and probe the ledge, avoiding the central opening. Height minus pocket depth should be 0.50 mm.','Select one 25 × 35 × 0.50 mm washer with a micrometer if available. Lay it flat on the ledge. Check for rocking and binding.','Hold plates 06 and 12 on a poor fit. This coupon checks the pocket diameter only. Final spindle height and running clearance require the lid and spindle.'],
['Measure the blank and compare the real board including its tallest component. Mark USB orientation and check cable access.','If plate 07 exists, use a 1 mm insulating pad and two loose straps. Slide ties clear of controls. Trial-close the lid without force.','The block omits plugs, solder and headers. Hold the shelf if the actual board exceeds this envelope. Leave assembly fit pending without the shelf.'],
['Measure length and height on broad flats. Measure case depth between flat sides away from the discs. Measure overall depth across both projections.','Compare the unpowered actuator with the blank. Check mounting ears, cable exit, horn, center retainer and spline separately. If plate 05 exists, offer the blank to the supported open tub.','Hold servo purchase or installation if anything differs. The proxy cannot establish bolt pattern, torque or clearance under motion. Never support Marc on it.']]
header=fields+['Object','Feature','Nominal mm','Measured mm','Error mm','Coupon result','Assembly result','Notes']
with open(d/'Measurements.csv','w') as f:
 w=csv.writer(f);w.writerow(header)
 for i,n in enumerate(names):
  for a,b in dims[ranges[i]:ranges[i+1]]:w.writerow(['']*len(fields)+[n,a,b,'','','Pending','Pending',''])
s='''<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Marc • Plate 00</title><style>
body{font:16px/1.4 system-ui;color:#183b3c;max-width:870px;margin:auto;background:#f5f3ec}section{padding:28px;background:white;margin:12px 0}h1,h2,h3{line-height:1.1;color:#005c59;margin:12px 0}small{letter-spacing:.09em;color:#006861;font-weight:bold}aside{background:#fff0d4;padding:12px;margin:12px 0}table{border-collapse:collapse;width:100%}td,th{padding:4px;text-align:left;border-bottom:1px solid #ceddd8}input,select,button{font:inherit;border:1px solid #aec3bf;border-radius:4px;padding:4px;max-width:100%;box-sizing:border-box}td input{width:88px}label{display:block;margin:6px 0}label input{width:66%}button{background:#065b56;color:white;padding:10px}a{color:teal}li{margin-bottom:5px}.bar{position:sticky;top:0;background:#185151;color:white;padding:10px}svg{width:100%}.notes{width:100%}
@page{size:letter;margin:.46in}@media print{body{font:9.8pt/1.22 Arial;background:white;-webkit-print-color-adjust:exact}section{margin:0;padding:0;break-before:page}section:first-of-type{break-before:auto}.bar,button{display:none}input,select{background:white;padding:2px}h2{font-size:18pt}td,th{padding:2px}section:nth-of-type(2) td{padding:1px}svg{max-height:175px}aside{padding:9px}}
</style><div class=bar><button onclick="save()">Export measurements CSV</button> <span id=msg>Export before closing.</span></div>'''
def page(i,t):
 global s
 s+=('</section>' if i>1 else '')+f'<section><small>MARC &nbsp; / &nbsp; V8.4 &nbsp; • &nbsp; PLATE 00 &nbsp; / &nbsp; 0{i}</small><h2>{t}</h2>'
page(1,'Office handoff · five PETG fit tests')
s+='''<p>Extract the entire ZIP to the work laptop. Start with <a href="Prompts.md">Prompts.md</a> for Codex or follow this guide directly. Open <b>00-Fit84-PETG.3mf</b> in Bambu Studio. Use Parts only for individual reprints.</p>
<svg viewBox="0 0 680 160"><rect width="680" height="160" rx="12" fill="#eef5f2"/><g fill="#09766d" fill-rule="evenodd"><circle cx="55" cy="76" r="28"/><circle cx="55" cy="76" r="17.7" fill="#eef5f2"/><circle cx="120" cy="96" r="8"/><circle cx="120" cy="96" r="5.7" fill="#eef5f2"/><circle cx="230" cy="66" r="62"/><circle cx="230" cy="66" r="55" fill="#94cdc1"/><circle cx="230" cy="66" r="37" fill="#eef5f2"/><rect x="333" y="55" width="82" height="63"/><rect x="470" y="15" width="159" height="112"/><rect x="472" y="5" width="67" height="131"/></g><g font-size="13" fill="#173f3d" text-anchor="middle"><text x="55" y="152">1 · 623</text><text x="120" y="152">2 · M3</text><text x="230" y="152">3 · Shim</text><text x="375" y="152">4 · S3</text><text x="550" y="152">5 · Rocker</text></g></svg>
<p>Identification sketch, viewed from above. Match by shape if Studio rearranges the objects.</p>
<aside>Assumed office setup · H3C, one standard-flow 0.4 mm nozzle, textured PEI, dry Bambu PETG HF. Verify the tool and spool in person. For a different setup use its compatible presets. This 3MF contains geometry only.</aside>
<h3>Before slicing</h3><ol><li>Load as five individual objects. Decline a single multipart object. Center the group together, flat faces down, shim ledge up. Check all objects are clear of machine exclusion zones.</li><li>Set millimeters, 100% XYZ. Match Dimensions.csv. The large ring is 40 mm across. Assign the same PETG to all five.</li><li>Use the settings on page 2. Save as a new local project. Do not change the shared defaults.</li></ol>
<h3>Record the run</h3>'''
for a in fields:s+=f'<label>{a} <input class=run></label>'
page(2,'Bambu Studio · starting settings')
s+='<table>'
for i,row in enumerate(csv.reader(open(d/'Settings.csv'))):
 s+='<tr><td>'+escape(row[1])+'</td><td><b>'+escape(row[2])+'</b></td></tr>'
s+='''</table><h3>Preview before sending</h3><ol><li>Inspect layer 1 and several later layers. Check the tiny M3 perimeter is continuous and its hole remains open. At Z 0.50 mm the shim floor should finish. Confirm the central 24 mm opening and the larger pocket remain empty.</li><li>Only the rocker needs support review. Check the underside of both disc projections. If object overrides are unavailable, print the four gauges alone, then the dummy with supports. Keep the shim pocket and all bores support-free.</li><li>Record grams and time. Use the office leveling procedure. Watch layer 1 and cancel on lifted or missing rings. After cooling, remove supports and external brim. Label the pieces. Do not sand or drill before measuring.</li></ol>
<p>Reference · <a href="https://github.com/bambulab/BambuStudio/tree/master/resources/profiles/BBL">Bambu Studio system profiles</a>. Process values are trial settings. Actual toolpaths have not been verified.</p>'''
for i,n in enumerate(names):
 if i in [0,2,3]:page({0:3,2:4,3:5}[i],['Wheel gauges','','Stationary neck washer','Electronics and actuator blanks'][i])
 if i==0:s+='<aside>Cool to room temperature. Clean and zero the calipers. Measure twice with light pressure. Record the repeatable value. Error = measured minus nominal. An error over 0.15 mm is a review flag only. A failed physical fit overrides dimensional agreement.</aside>'
 s+=f'<h3>{i+1} · {n}</h3><ol>'+''.join('<li>'+a+'</li>' for a in tests[i])+'</ol><table><tr><th>Feature</th><th>Target mm</th><th>Actual mm</th><th>Error mm</th></tr>'
 for j in range(ranges[i],ranges[i+1]):
  a,b=dims[j];s+=f'<tr><td>{a}</td><td>{b:.2f}</td><td><input class=dim aria-label="{n} {a}" type=number step=.01 min=0></td><td class=delta>—</td></tr>'
 s+='</table><p>'+''.join(a+' <select class=result><option>Pending</option><option>Pass</option><option>Hold</option></select> ' for a in ['Coupon','Assembly'])+'</p><input class=notes placeholder="Notes / next action">'
 if i==2:s+='<h3>Calculated checks</h3><p id=seat>Dial in pocket depth and washer thickness separately.</p><aside>Keep the V8.4 washer below the spindle flange. The real lid pocket is 1.50 mm deep. With a 0.50 mm shim and 1.45 mm flange, the flange top should stand 0.45 mm above the lid. Check this again on plates 06 and 12.</aside>'
s+='''<p>Export one CSV per run. Change one variable and repeat only the failed object. Keep the original readings.</p></section><script>'''
s+='const [labels,features,starts,cols]='+json.dumps([names,dims,ranges,header])+';'
s+='''const group=c=>Array.from(document.querySelectorAll('.'+c)),values=c=>group(c).map(e=>e.value),controls=Array.from(document.querySelectorAll('input,select'));
function update(){let a=values('dim');group('delta').forEach((e,j)=>{let d=Number(a[j])-features[j][1];e.textContent=a[j]===''?'—':d.toFixed(2);e.style.color=Math.abs(d)>.15001?'#ac4213':'#164b41'});if(a[13]&&a[14])document.getElementById('seat').textContent='Ledge thickness '+(a[13]-a[14]).toFixed(2)+' mm · target 0.50 mm';else document.getElementById('seat').textContent='Measure height and pocket depth to calculate the ledge.';try{localStorage.marcP00=JSON.stringify(controls.map(e=>e.value))}catch{}}
try{JSON.parse(localStorage.marcP00).forEach((v,i)=>controls[i].value=v)}catch{}document.oninput=update;update();
function save(){let rows=[cols],m=values('dim'),r=values('result');labels.forEach((n,i)=>{for(let j=starts[i];j<starts[i+1];j++)rows.push([...values('run'),n,...features[j],m[j],m[j]===''?'':(m[j]-features[j][1]).toFixed(2),r[2*i],r[2*i+1],values('notes')[i]])});let link=document.createElement('a');link.href=URL.createObjectURL(new Blob([rows.map(row=>row.map(x=>'"'+String(x).replaceAll('"','""')+'"').join(',')).join(String.fromCharCode(10))],{type:'text/csv'}));link.download='Marc-00-'+Date.now()+'.csv';link.click();document.getElementById('msg').textContent='Check Downloads for the CSV before closing.'}</script>'''
(d/'Start.html').write_text(s)
