"""From repository root run python tools/office_kit.py with pypdf, Playwright Core and Chrome."""
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile,ZIP_DEFLATED
from pypdf import PdfReader,PdfWriter
from html import escape
from decimal import Decimal
import csv,io,subprocess,shutil
root=Path(__file__).resolve().parents[1]
office=root/'office'
cad=root/'marc/v8/V8.4'
bom=list(csv.reader((cad/'Prime-Pololu.csv').open(encoding='utf-8-sig')))[1:]
specs=[
('623ZZ','1 × 623ZZ shielded bearing','3 × 10 × 4 mm','15','00'),
('25 × 35 shim','1 × flat neck shim','25 ID × 35 OD × 0.50 mm','80','00'),
('M3 × 40 socket','1 × M3 × 40 socket screw','Rear axle sample. Borrow an actual intended M3 if available.','50','00'),
('M2 Phillips pan','4 × M2 × 6 low pan screws','Flat underside. Confirm kit contains four 6 mm lengths. No countersunk heads.','550 assorted','13S'),
('White PETG','1 × light PETG spool','1.75 mm. Check spool profile and available grams.','1 kg','00–13S'),
('Black PETG','1 × black PETG spool','1.75 mm. Black reduces camera reflections.','1 kg','14S')]
out=io.StringIO()
writer=csv.writer(out,lineterminator='\n')
writer.writerow(['Stage','Need if missing','Check','Listed pack','Saved pack USD','Candidate URL','On hand / buy / skip'])
rows='';total=Decimal(0)
for i,(key,item,check,qty,stage) in enumerate(specs):
 row,=[r for r in bom if key in r[1]]
 price=Decimal(row[3]);total+=price
 if i==3:hardware=total
 url=row[-1];writer.writerow([stage,item,check,qty,price,url,''])
 rows+=f'<tr><td><input type=checkbox> {stage}</td><td><b>{item}</b><br>{check}</td><td>{qty}</td><td><a href="{escape(url)}">${price} ↗</a></td></tr>'
bring=[
('Phone','1 bare base Galaxy S22 (SM-S901), charged, plus the intended straight USB-C cable. Remove the case. Record any protector.'),
('Measure','1 caliper with at least 150 mm range and soft jaw covers. Bring a 200 mm ruler or longer calipers for the 184 mm bezel. Add thin plastic shims of known thickness, a flashlight and a micrometer if available.'),
('Retain','4 soft rear pads cut to 4 × 8 mm each, spare thin soft pads for perimeter lands, low-tack tape and microfiber mat. Bring a selection of thicknesses. Choose after measuring the gaps.'),
('Fasten','Matching precision hand driver, M2 × 0.4 tap and holder for trial threads. Bring tweezers, flush cutters, deburring tool and small tray for the tiny ring.'),
('Office','Laptop with Bambu Studio, the extracted folder and a browser. Check access to the machine, build plate and dry filament. Bring a pen for the paper guide.')]
for item,check in bring:writer.writerow(['Bring',item,check,'','','',''])
writer.writerow(['Optional','Existing headerless Waveshare ESP32-S3-Zero or actual servo','Only for comparisons. Do not order for this test.','','','',''])
html="""<!doctype html><html lang=en><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Marc • One office visit</title>
<style>
*{box-sizing:border-box}body{background:#e7eeeb;color:#163a36;font:16px/1.4 Arial,sans-serif;margin:auto;max-width:860px}
section{background:white;padding:32px;margin:16px 0;border-radius:14px}small{font:bold 12px monospace;letter-spacing:1.4px;color:#226962}
h1{font-size:2.1em;letter-spacing:-.04em;line-height:1.1;margin:.3em 0}h2{font-size:1.22em;margin:.8em 0 .25em}p{margin:.43em 0}
table{border-collapse:collapse;width:100%;font-size:.91em}td,th{border-bottom:1px solid #cadad5;text-align:left;padding:.45em}th{background:#154742;color:white}td:first-child,td:last-child{white-space:nowrap}a{color:#066458;font-weight:bold}aside{padding:.8em;background:#fff1d5;border-left:4px solid #e69c36;margin:.7em 0}input{vertical-align:middle}label{display:block;margin:.55em 0}nav{display:flex;gap:18px;flex-wrap:wrap;margin:16px 0}
@media(max-width:600px){section{padding:12px}table{font-size:12px}td,th{padding:3px}td:first-child{white-space:normal}}
@page{size:letter;margin:.48in}@media print{body{background:white;font:10.5pt/1.28 Arial;print-color-adjust:exact;-webkit-print-color-adjust:exact}section{padding:0;margin:0}section+section{break-before:page}nav{display:none}h1{font-size:25pt}a{color:#135b57}}
</style>
<section><small>MARC V8.4 &nbsp; / &nbsp; OFFICE KIT &nbsp; • &nbsp; 01</small>
<h1>Buy only what’s missing</h1>
<nav><a href="Bench.pdf">12-page bench guide</a><a href="Checklist.csv">Packing CSV</a><a href="Office00/Start.html">Plate 00 log</a><a href="Marc-S22/Start.html">S22 log</a></nav>
<p>Check the parts bin first. Tick each item once packed. Use Checklist.csv to keep a permanent inventory. Price links are saved US Amazon candidates from the project BOM. Verify seller, dimensions, quantity, shipping and Prime before checkout.</p>
<table><tr><th>Stage</th><th>Actual need</th><th>Pack</th><th>USD</th></tr>"""+rows+f"""</table>
<aside><b>Saved pack totals</b> &nbsp; ${hardware} for the four hardware packs, or ${total} with both spools. These estimates exclude tax, shipping, phone, tools and consumables. Single pieces or borrowed stock can cost much less. No Pololu order needed.</aside>
<h2>Bring or borrow</h2>"""+''.join(f'<label><input type=checkbox> <b>{a}</b> · {b}</label>' for a,b in bring)+"""
<h2>Leave off this order</h2>
<p>Skip motors, controller, rocker servo, power hardware, locknuts, the 6805 bearing, PLA-CF and TPU. Bring an existing board or servo only if available. The two printed envelopes can be measured without electronics. Mark hardware fit pending when absent.</p>
<p><b>Before leaving home</b> · Open START.html from the extracted ZIP. Check both log links offline. Keep each run in its own folder and use the same ID in both logs.</p></section>
<section><small>MARC V8.4 &nbsp; / &nbsp; OFFICE KIT &nbsp; • &nbsp; 02</small>
<h1>Four plates, ten pieces</h1>
<p>Keep jobs separate. Open each 3MF as geometry at 100% in mm. Preserve supplied orientations and independent parts. Do not import the duplicate STLs. Verify the actual machine, nozzle, surface and spool. The guides assume a 0.4 mm standard-flow H3C with textured PEI and PETG HF. Use the matching system profile if different.</p>
<aside>Before the first job, check filament remaining against each slice, inspect Preview and confirm the bed is clear. Plate 00 uses 0.10 mm layers. Change to 0.16 mm for the S22 jobs. First layer is 0.20 mm throughout. No powered chassis, charging or servo tests.</aside>
<h2>1 &nbsp; Plate 00 · light PETG · five pieces · pages 3–7</h2>
<p><a href="Office00/00-Fit84-PETG.3mf">00-Fit84-PETG.3mf</a> in Office00. Follow page 4 for supports and brim. Inspect the M3 ring and shim ledge before sending. Test the cooled bearing seat, M3 ring, neck shim, board block and rocker dummy. Log to Office00/Start.html and export.</p>
<p>Stop for sizing or extrusion problems before making larger prints. An unavailable board, servo or wheel stack stays pending. An isolated wheel issue holds the affected wheel parts. It need not block an independent head gauge if dimensions are reliable.</p>
<h2>2 &nbsp; Measure S22, then 03S · light PETG · one piece · pages 8–11</h2>
<p>Measure phone and cable on page 9. In Marc-S22/plates open <a href="Marc-S22/plates/03S-S22-gauge-PETG.3mf">03S-S22-gauge-PETG.3mf</a>. Use page 10 settings. Print screen down. Compare cooled dummy to page 11 and real phone. No phone available? Stop after the gauge. Resolve key, island, plug or scale mismatches before printing the face.</p>
<h2>Optional &nbsp; M2 pilot trial · before 13S</h2>
<p>If the screw and material combination is untested, slice <a href="Optional/Thread-strip.stl">Optional/Thread-strip.stl</a> alone at 100%, 68 × 16 × 12 mm, holes vertical, 0.16 mm, four walls, no support. Use the same PETG as 13S. From the notched end the first three bores are 1.64, 1.72 and 1.80 mm. Trial tap the second bore M2 × 0.4. Hand-test a bridge screw. Stop for cracking, stripping or resistance. This strip is extra.</p>
<h2>3 &nbsp; 13S · light PETG · three pieces · pages 10–11</h2>
<p><a href="Marc-S22/plates/13S-Bezel-PETG.3mf">13S-Bezel-PETG.3mf</a> includes bezel, flat Bridge-1 and raised Bridge1. Inspect narrow bridge contact and 4 mm brim. Measure cooled parts, screw pilot access and USB opening before continuing.</p>
<h2>4 &nbsp; 14S · black PETG · one piece · pages 10–12</h2>
<p><a href="Marc-S22/plates/14S-Mask-Black-PETG.3mf">14S-Mask-Black-PETG.3mf</a> is the mask. Inspect the flare. Dry-fit with the dummy first. Complete three removals before a supported phone check. Export Marc-S22/Start.html results. Keep original S23 parts and plates 15–16 on hold.</p>
<aside>Save both CSVs privately. Photograph the fit and note the first failed step. Page numbers above refer to the combined PDF. The two individual guides retain their own local numbering.</aside>
</section></html>"""
with TemporaryDirectory() as folder:
    d=Path(folder)
    for name in ['Plate00.zip','Marc-S22-Office.zip']:
        with ZipFile(office/name) as z:
            z.extractall(d)
    (d/'Optional').mkdir()
    shutil.copyfile(cad/'STL/Thread strip.stl',d/'Optional/Thread-strip.stl')
    (d/'START.html').write_text(html)
    (d/'Checklist.csv').write_text(out.getvalue())
    (d/'Work-laptop.txt').write_text("""Open this extracted folder in Codex. Paste the paragraph below, or use START.html directly.

Read START.html and Bench.pdf for Marc V8.4. Check what I brought against Checklist.csv. Confirm the office Bambu model, nozzle, plate and material before applying settings. Guide me through one stage at a time, beginning with Plate 00. Check the slice and stop at Preview for each job. Do not send jobs, place orders, change shared settings or publish raw results. Use the prompts in Office00 and Marc-S22 as needed. Keep the same run ID for both logs. Record which checks are pending and keep plates 15 and 16 on hold.""")
    js="""const {chromium}=require('./lab/node_modules/playwright-core');
(async()=>{const b=await chromium.launch({channel:'chrome'});try{
const p=await b.newPage(),fs=require('node:fs'),url=require('node:url')
await p.goto(url.pathToFileURL(process.argv[1]+'/START.html').href)
for(const href of await p.evaluate(()=>[...document.links].map(a=>a.href))){
 if(href.startsWith('file:')&&!href.endsWith('/Bench.pdf')&&!fs.existsSync(url.fileURLToPath(href)))throw Error(href)
}
await p.pdf({path:process.argv[1]+'/front.pdf',preferCSSPageSize:true,printBackground:true})
}finally{await b.close()}})()"""
    subprocess.run(['node','-e',js,folder],cwd=root,check=True)
    writer=PdfWriter()
    for filename,title,count in [('front.pdf','Packing and job order',2),('Office00/Bench.pdf','Plate 00',5),('Marc-S22/Bench.pdf','S22 head',5)]:
        pdf=PdfReader(d/filename)
        assert len(pdf.pages)==count,(filename,len(pdf.pages))
        for page in pdf.pages:
            if filename=='front.pdf':
                for ref in page.get('/Annots',[]):
                    action=ref.get_object().get('/A',{})
                    if str(action.get('/URI','')).startswith('file:'):
                        del ref.get_object()['/A']
        writer.append(pdf,outline_item=title)
    writer.write(d/'Bench.pdf')
    assert len(PdfReader(d/'Bench.pdf').pages)==12
    for filename in ['Bench.pdf','Checklist.csv']:
        shutil.copyfile(d/filename,office/('Visit-'+filename))
    dest=office/'Marc-V84-Office.zip'
    with ZipFile(dest,'w',ZIP_DEFLATED) as z:
        for f in sorted(d.rglob('*')):
            if f.is_file() and f.name!='front.pdf':
                assert b'/Users/' not in f.read_bytes(),f
                z.write(f,'Marc-Office/'+str(f.relative_to(d)))
    with ZipFile(dest) as z:
        assert z.testzip() is None
        paths=[n for n in z.namelist() if n.endswith('.3mf')]
        assert len(paths)==4
        for name in paths:
            file=Path(name).name
            orig=cad/'Office00'/file if file.startswith('00') else root/'marc/v8/S22/plates'/file
            assert z.read(name)==orig.read_bytes()
        print(total,len(z.namelist()),paths)
