from pathlib import Path
import csv,base64
pages=[
('Marc V8.2','Marc','V0  /  Assembly edition','Use this as a dry-fit plan. The assembled view combines the S23 head, neck, electronics, single rocker and conventional wheels. Robot-specific mounts and wiring still need physical validation. Keep the battery disconnected and substitute an inert pack and phone blank during fitting.',[
'Open Marc-V8.2.blend in camera view. Jump to frame 1 for the complete robot, 61 for the modules and 121 for phone access. The camera moves with the exploded view. The animation shows grouping, not a collision-free installation path.',
'Label trays 01–12 using Parts.csv. Match L and R to the file names. R carries the ST3215. The two sides share a beam, not a second rocker servo.',
'Bring a padded work surface, calipers, small square, tape, hand drivers, M3 hex nuts and a 2.5 mm hex key for the four M3 × 25 socket screws. Keep each module’s small hardware with it.'],
'Print boundary · Only the separate V8.1A.3 bench kit has prepared plates. Its test rails and deck do not fit this robot. Do not slice the Blender assembly.'),
('Plan the build','Modules','01  /  Work from the wheels up','The teal beam joins the wheel assemblies. The white tub pivots between them. Everything above the tub moves with it. Keep the front of the robot facing you while identifying parts.',[
'01 + 02   Prepare the wheel modules on the bench. Leave the cosmetic covers and center caps loose until you have checked the fasteners.',
'04 + 03   Fit the rocker interfaces before joining the frame. Drop the beam in from above while the opening is clear.',
'05 + 06   Load the battery cradle and power bay before the electronics shelf. Leave slack for removal.',
'07 + 08   Trial-fit the removable nose and lid, then check the neck interface with no head weight.',
'09–12   Assemble the head separately. Add the phone after checking that the head can be removed.'],
'Service order · Support the head before removal. Take off the lid and shelf for battery access. The exploded spacing is illustrative.'),
('Build the rolling base','Frame','02  /  Trays 01, 02 and 04','Set the tub on blocks so the pivot centers line up without hanging weight from the servo. Work with the drive and rocker power disconnected.',[
'Keep the front drive motor, gearbox, encoder and shaft together on each side. Position the rear idler with its bearings and spacers. Check the rear wheels spin freely. Do not force the geared wheels.',
'On L, check that the 6804 bearing sits square, the keeper retains the outer ring and the hub and retainer contact the inner ring. Stop if the seal rubs or the joint binds.',
'On R, check the servo body in the tub before closing the wheel side. Present the backer and horn to the boss with the servo unplugged. Confirm spline, center retainer and screw engagement against real hardware. Stop at a loose mockup if neutral is unknown.',
'Bring both sides to the supported tub. Verify the wheel contact points lie flat and route both motor leads clear of the pivot. Keep all four beam pockets accessible.'],
'Open item · The body model retains the earlier pivot layout. The bench fixture’s stops, fastener lengths and retention details are not validated for these wheel shells. Never back-drive the servo to check pitch.'),
('Drop in the beam','Joint','03  /  Tray 03','The V8.1A.3 beam moves 12.5 mm toward the face. Its new seats are integrated into the inner wheel shells. The outer ribs straddle each seat. No aluminum tube, separate caps or drilling.',[
'Inspect the keys, ribs and the narrow webs near each bolt hole. Remove loose support material. Insert two M3 hex nuts under each seat. Hold them with removable tape if needed.',
'Lower the beam straight down with its broad flat face up. Center each 10 mm key in its 10.34 mm slot. Press only with your fingers. Both shoulders should land together.',
'Start four M3 × 25 socket screws from above. Engage all nuts before snugging diagonally in small steps. Stop if a nut spins, a rib spreads or a shoulder lifts.',
'Remove tape. Compare rail spacing at the front and rear. Check the encoder housings and motor leads clear both shoulders. Mark each screw and joint with a witness line.'],
'Check · If the beam will not seat, try the separate fit coupons before changing the wheel shell. Do not pull mismatched printed parts together with the bolts.'),
('Stack the electronics','Stack','04  /  Trays 05, 06 and 07','The green tray goes below the logic shelf. The battery pack and cradle sit 2 mm farther toward the center so the tray can pass the fixed shelf bracket.',[
'With both shelf brackets in place, lower the empty cradle on the L side. Use a dummy pack. Confirm it can be lifted out without bending the bracket.',
'Trial-fit the rear power bay, regulator and bus adapter. Leave connector exits exposed. Label the two motor leads, rocker, neck and ear harnesses before routing.',
'Place the controller, motor driver and IMU on the removable shelf. Bring leads above the shelf edge before seating it. Leave enough slack to lift it without pulling a connector.',
'Lower the lid with its attached nose vertically. Watch the front beam and the cable exits. Check the seam all around. Lift the lid and remove the shelf once to prove service access.'],
'Open item · Board shapes are placement estimates. Battery retention, board standoffs, lid latches, harness lengths and electrical protection are not released. No live pack or charging during this trial.'),
('Fit the neck and face','Face','05  /  Trays 08–12','The face stack runs from the bezel and black mask through the S23 to the ivory frame and rear cover. The eye shapes are display artwork. They are not loose parts.',[
'Seat the collar and 6805 bearing on the lid. Check the spindle, tongue, shim and stop against tray 08. Leave the yaw servo disconnected. Support the frame independently.',
'Fit the ear diffusers and RGB boards into the frame. Bring both leads to the center and leave a service loop at the neck. Keep wires out of screw bosses and bearing surfaces.',
'Use a phone blank first. Check the camera recesses, button clearance, screen opening and charging plug access. Try removing the blank without flexing the screen area.',
'Offer the mask and bezel from the front and the vented cover from behind. Start all four rear screws by hand only after checking depth. Leave the real phone out until retention and removal have been proven.'],
'Open item · The head separation shows access direction. Neck attachment, phone extraction, cable bends and yaw travel have not been swept. Do not clamp the phone glass.'),
('Prove the service order','Service','06  /  Unpowered acceptance','Record each snag by tray number and Blender object name. Focus first on whether one person can remove and reinstall a module without prying or trapping wires.',[
'Lift the supported head off its mount. Check access to both ear leads and the neck connector. Remove the face blank and reseat it without disturbing the wheel assemblies.',
'Lift off the lid and nose. Remove the logic shelf, then the inert pack and cradle. Confirm no lead must be cut or pulled tight.',
'Inspect both front seats, the four beam screws, drive housings and wheel clearance. Check witness marks before and after refitting the upper modules.',
'Record the first blocked tool path, any captive screw you cannot reach and the time needed to reach the battery. Leave power off until retention, stops, wiring and electrical checks are complete.'],
'Geometry review · Pitch sampled every 1° from −8° to +8°. Five small intersections remain in the phone display and camera representation. Vertical insertion was sampled every 1 mm for the beam, screws, lower tray, shelf and lid. Tools, wire bundles, tolerances and real loads were excluded.')]
s="""<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Marc V8.2 | Assembly edition</title>
<style>*{box-sizing:border-box}body{margin:auto;max-width:930px;background:#eeeae2;color:#163b39;font:16px/1.48 system-ui}section{background:white;padding:5%;margin:24px auto;border-radius:18px;display:flow-root}small,strong{color:#08716d;letter-spacing:.08em}h1{font-size:2.1em;line-height:1.12;margin:.4em 0}img{width:48%;float:right;margin:0 0 18px 24px;border-radius:12px}label{display:block;padding:10px 0;border-top:1px solid #d9e3dc}input{accent-color:teal}aside{clear:both;background:#fbefdb;padding:14px;border-left:4px solid #e49931}nav{position:sticky;top:0;background:#153c39;color:white;padding:12px}a{color:inherit}nav a{padding:6px}section{scroll-margin-top:75px}@media(max-width:620px){img{float:none;width:100%;margin:8px 0}nav{font-size:13px}}@page{size:letter;margin:.52in}@media print{body{font:11pt/1.4 Arial;background:white}nav{display:none}section{padding:0;margin:0;break-after:page}section:last-of-type{break-after:auto}img{width:47%}aside{print-color-adjust:exact}}</style><nav>Marc &nbsp; / &nbsp; """+''.join(f'<a href="#p{i}">{i:02}</a>' for i in range(7))+' <output></output></nav>'
for i,(title,pic,tag,intro,steps,note) in enumerate(pages):
 s+=f'<section id=p{i}><small>MARC &nbsp; / &nbsp; V8.2 &nbsp; · &nbsp; {tag}</small><h1>{title}</h1><a href="{pic}.png"><img alt="{title}" src="{pic}.png"></a><p>{intro}</p>'
 for j,line in enumerate(steps,1):s+=f'<label><input type=checkbox> <strong>{j:02}</strong> &nbsp;{line}</label>'
 s+=f'<aside>{note}</aside></section>'
Path('Start.html').write_text(s+"""<script>let boxes=[...document.querySelectorAll('input')];function show(){document.querySelector('output').value=boxes.filter(x=>x.checked).length+' / '+boxes.length;try{localStorage.marc82=JSON.stringify(boxes.map(x=>x.checked))}catch{}}try{JSON.parse(localStorage.marc82).forEach((v,i)=>boxes[i].checked=v)}catch{}document.onchange=show;show()</script>""")
