from pathlib import Path
import csv
pages=[
('Marc V8.4','Marc','00   •   Office build','Start with plates 00–03. The goal is an unpowered, serviceable mockup that accepts the phone blank and inert battery block. 00 and 19 are new. Replace plates 06, 07, both 08, both 09 and 12 together. No printed or powered prototype has been verified.',[
'Unzip everything. Open Start.html for a saved checklist, Assembly.pdf for the bench and Hardware.csv for counts. Plate numbers 08, 09 and 10 each have an L and R file.',
'Use the V8.4 parts together. The left bearing stack, tub, shelf, lid and head mounts have changed. Keep V8.1A.3 bench rails separate.',
'In Marc-V8.4.blend use camera view at frame 1 for neutral, 61 for the modules and 121 for phone service. Group 13 shows wire clearance at neutral. Orange marks new fasteners.',
'Bring calipers, hand drivers, a short bit, a square, a padded mat, a marker and labelled trays. Use the printed dummies in place of all powered devices.'],
'Build limit · A fit trial can proceed now. Power distribution, charging, battery protection, mechanical travel stops and the actual yaw horn coupling remain unresolved. Keep the phone and a live cell out of this build.'),
('Check the printer first','Modules','01   •   00–03 / fit pieces','Open each 3MF as independent objects in Bambu Studio. Set the actual printer, nozzle, build surface and material. Keep millimetres and 100% scale. These are geometry plates without machine profiles, support settings or G-code.',[
'01 PETG · From the notched end the strip bores are 1.64, 1.72, 1.80, 2.48, 2.56, 2.64, 3.40 and 2.44 mm. Try M2 and M3 in the respective middle pilots. Cut trial threads with a matching tap. Reject splitting or stripped threads.',
'Check the 6804 seat with light hand pressure. Try the 02 solid PLA-CF key on the PETG seat with two M3 × 25 and nuts. Both shoulders must sit flat. Use the nozzle specified for your spool.',
'03 · Measure the printed phone, pack and two bay blanks. Compare with hardware including leads and headers before committing to large shells. Record dimensions in Fit-log.csv.',
'For PETG start with 0.16 mm layers, four walls, five top and bottom layers and 30% infill on a 0.4 mm nozzle. Use the material profile for temperature. Inspect every layer and support overhangs.'],
'Stop on any mismatch · Never globally rescale the assembly to fix a single hole. PlateManifest.csv links the file names, materials and slicing notes. Individual STL files duplicate the plate geometry.'),
('Make the two wheel sides','Frame','02   •   08–11 / left and right','Keep the cosmetic covers, trim and plugs off until the pivot and axle checks pass. The R side accepts the rocker servo. Look for the long through-bolt boss on L.',[
'Seat four M3 inserts per side bridge only after checking the printed bore against your insert. Trial-fit the inner and outer plates with two M3 × 6 inboard and two M3 × 8 outboard. Remove the outer plate for access.',
'Fit each motor with two M1.6 × 3 screws. Align the 1079 hub set screw with the shaft flat. Use four #2-56 × 5/16 screws per hub. Join the disc and front core with four M3 × 14 and nuts. Seat the flexible tread evenly.',
'Before closing the core, install the axle head and 1 mm seat from inside. Keep the two sides labelled. Follow the next page for the complete stack.',
'Check the side bridge does not pull the inner and outer plates out of parallel. Verify driver clearance before installing cosmetic panels.'],
'Do not mix generations. The previous 624 bearings and brass sleeves do not fit the new wheel seats. Both sides use M3 fasteners.'),
('Build the 623 axles','Axle','02A   •   Plates 00 and 19','The rear stack is shown separated. The two large discs are 623ZZ bearings. Print the ten smaller spacer parts on plate 19 flat on their ends. Use solid PETG, 0.10 mm layers and no internal supports. Sort by measured height.',[
'Check plate 00 first. A real 623ZZ should seat squarely in the 10.10 mm test ring. Verify the actual M3 screw passes through the 3 mm bearing by hand. Reject tight threads, excess play or shield contact.',
'Driven side, inside to outside · M3 × 16 head, 1 mm printed washer, one 623ZZ inside the core, 2 mm printed spacer, outer plate and nylon locknut. Install the bearing from the outside. Do not press through its inner race.',
'Rear, from tub outward · locknut, existing printed collar, inner rail, 2 mm spacer, 623ZZ, 11 mm spacer between bearings, 623ZZ, 2 mm spacer, outer plate, M3 × 40 head. Insert the center spacer before the second bearing.',
'Use the loose bolt as an alignment guide. Check the rear wheel turns independently and both bearings sit flat with no end float. Do not use tightening force to close gaps.'],
'The front captured length is 1 + 4 + 2 + 4 = 11 mm. The rear is 4 + 4 + 2 + 4 + 11 + 4 + 2 + 4 = 35 mm. Each bolt leaves 5 mm for its nut. Printed rings and threaded shanks need bench verification.'),
('Join the rocker and beam','Joint','03   •   04–05 / 08','Install the two 6804 bearings from the sides of the tub. Secure each keeper with five flush M2 × 6 flat heads. The keeper must retain the outer race without rubbing. Support the tub at axle height.',[
'L · Seat the stepped boss through the bearing from outside. Its small spigot enters the rail. Put the retainer against the inner race from inside. Insert M3 × 22 from outside and a locknut inside. Check nylon engagement, end play and free motion. No L backer.',
'R · Use the loose plate 00 dummy to check space. Do not attach a load to this proxy. For a future servo, verify the matching horn, center retainer and backer before fitting the outer boss and rail. Check two M2 × 5 case and four M2 × 14 horn screws against the real threads. Stop at a loose fit if neutral is unknown.',
'04 · Beam broad face down, keys up. Try five walls and 12 top and bottom layers, 45% gyroid and solid end modifiers over the outer 13 mm each side. Inspect bolt paths before slicing.',
'Capture two M3 nuts per rail. Drop in the beam. Start all four M3 × 25 before snugging diagonally. Confirm equal front and rear spacing. Leave loose guards and both side shells off until access checks pass.'],
'The through bolt and covers require this order. Do not force the servo shaft or turn the powered drive by hand. Guard attachment and wheel shell screw engagement are trial fits.'),
('Install the inert pack','Power','04   •   05 tub + 07 retainers','The cradle and power bay now print as part of the tub. In the picture the short teal bar captures the light blue block. The long bar covers both electronics blanks.',[
'Remove support from the cradle floor, pillow posts, lead notch and bearing pockets. Clear and tap pilots by hand with the parts empty. Fit the two retainers without blocks first.',
'Lower the 58 × 31 × 16 mm inert block into the cradle. Feed a mock lead through the rear notch before fitting the hold-down. Use two M3 × 10 on the short bar.',
'The bar seats against hard stops with a nominal 2.5 mm gap above the dummy. Fit removable soft shims against the dummy only. Eliminate rattle without bending the beam.',
'Place the 19 × 36 × 27 regulator and 19 × 39 × 27 adapter blanks in their matching pockets. Install the long strip with two M2 × 8. Nominal headroom is 4 mm. Check that both blocks can be removed after undoing the strip.'],
'These dimensions are mockups. Do not clamp a pouch cell, use the dummy gap as a battery recommendation or compress electronic components. Confirm the real pack, insulation, connector and venting requirements before redesigning for power.'),
('Mount the logic shelf','Stack','05   •   07 / shelf','The controller, driver and IMU sit above the pack and rocker. Fit the shelf before the lid. Check the actual underside of each board before choosing insulated mounting pads.',[
'Place a 1 mm insulating pad under each bare-board mockup. Use removable adhesive pads on flat areas only. No exposed pins against the shelf. Use paired slots for strain relief.',
'With shelf center as origin, +X is toward the rear and +Y toward R. S3-Zero center is (+1, −21), driver (−23, +24), IMU (+11, +24) mm. Align each long axis as shown. Keep connectors accessible.',
'The small board allocation uses a 23.5 × 18 × 6.5 mm envelope without headers. Check lid contact with a removable paper witness before using a real board. Do not assume pin headers will fit.',
'Bring the leads through the edge openings. Lower the shelf onto the four side supports. Start four M3 × 8 screws. Confirm you can lift it clear without untying anything attached to the tub.'],
'The lower shelf and battery area are now independently accessible after the lid is removed. Physical board hole patterns and actual plugs still need matching.'),
('Adjust the ESP32 mount','Shelf','05A   •   Plate 07','The shelf has four sliding strap slots on two parallel rows. Work with the removable shelf out of the robot. The cyan block is the controller clearance envelope. Use the plate 00 rectangle to test placement.',[
'Put an insulating pad on the solid landing between the slots. The two 23 × 2 mm slot pairs are centered at X 21 and 49, Y −34.5 and −7.5 mm in robot coordinates.',
'Thread two thin removable ties across the short dimension, with the heads clear of the board and lid. On the small blank start at X 28 and 42. Move each tie along its slots until it avoids the USB connector, buttons, antenna and parts.',
'Keep the flat underside of each strap below 1 mm thick. The shelf has only 1.6 mm nominal space above the servo. Check the underside before fastening. Do not tie across exposed components.',
'For the previous Feather try X 17 and 53, centered at X 36. Recheck pins, USB and lid. Different boards require different pin assignments and firmware.'],
'The slot positions are adjustable. The 27 mm row spacing is fixed. Avoid fitted headers. Tie heads and the actual USB plug were not modeled. Remove the lid for programming if necessary.'),
('Route before closing','Routes','06   •   Cable mockup','Use soft cord first. At frame 1 hide the head and lid to inspect the color paths. Loom.csv reports centerline lengths with no allowance for bends or service slack. These are routing guides, not cut lengths or electrical connections.',[
'Blue · Bring the motor leads in from the front side openings, clear of both keys. Route up around the front shelf edge to the driver. Keep a free loop between fixed motors and tilting tub.',
'Orange · Route from the servo bus toward the rear shelf notch, up through the notch and over the bay wall. Red represents the dummy pack lead through its own opening. Keep the two paths separate.',
'Green · Bring the head lead through the 8 × 13 mm lid opening behind the collar. Anchor loosely at the slots. Form a loop outside the rear of the neck and bring it through the low rear-cover opening. Split to yaw and each ear shoe.',
'Mock unplugging all module leads before lifting the shelf. Mark connector positions. Replace cords with measured harnesses only after checking plug passage, bend radius, yaw and pitch slack.'],
'Model diameters are 3.5 mm for main paths and 2.5 mm for ear branches. Only neutral centerline clearance was tested. Sharp corners are schematic. There is no wired USB connection to the phone.'),
('Set the stationary washer','Washer','07A   •   Plates 00, 06 and 12','The bottom silver ring sits inside the revised lid. The top ring is the 6805 bearing. Between them is the new white spindle with a shallow flange. The washer now supports the stationary spindle instead of rubbing against moving bearing parts.',[
'Measure the shim kit with calipers. Select one flat 25 mm ID × 35 mm OD × 0.50 mm washer. Do not stack thinner pieces. Confirm it enters the 35.6 mm test pocket and the spindle pilot enters without force.',
'Clear the recess and support debris. Place the shim in the lid first. Point the short 24.5 mm pilot down. The 27.9 mm flange should rest evenly on the shim.',
'Align both M2 underside screws. Snug evenly while supporting the spindle. Stop if the shim buckles or the spindle rocks. Check that the flange top sits 0.45 mm above the lid.',
'Add the bearing and collar only after checking the height. There should be no contact between the stationary shim and the moving assembly.'],
'Nominal pilot clearance above the floor is 0.05 mm. Print the spindle at fine resolution and check the actual seating surfaces. Never use the previous flat spindle with this lid.'),
('Fasten the lid and neck','Service','07   •   06 and 12','Complete the spindle from below while the lid is separate. Once the head is attached its frame obstructs two lid screws.',[
'With the washer and spindle installed, check both M2 × 8 screws from below. Confirm both heads are clear of the electronics. Thread the mock neck lead before lowering the lid.',
'Lower the lid and nose as one piece. Confirm the seam closes without force. Use four M3 × 14 from above. Leave the head off until all four are seated.',
'Place the 6805 bearing and collar around the spindle. Check the bearing enters the collar squarely. Install the stop cap with two M2 × 6 low heads before installing the frame or servo.',
'Use a short hand bit through the open frame to install four M2 × 8 into the collar. Check that both ears face upward. Fit the yaw dummy without forcing the spline.'],
'The printed stop is part of the yaw study. It does not provide rocker travel stops. SG92R horn geometry and retention still require the actual servo. Keep the head supported while checking it.'),
('Capture the phone blank','Face','08   •   12–18 / head','Lay the bezel on a soft surface. Keep its front face protected. Use the supplemental S22 head guide in marc/v8/S22 instead of these legacy S23 head steps. Use 03S for the handset, 13S for the bezel and bridges, and 14S for the mask. Plate 00 is unaffected.',[
'Seat the black mask with thin removable tape outside the screen opening. Use removable edge pads at the front lands. The modeled gap near the long edges is about 0.45 mm. Keep the camera openings clear.',
'Place the dummy screen toward the mask. Fit both bridges across the back at ±40 mm with four M2 × 6 total. The rear gap is about 1.05 mm. Shim to the dummy, support the perimeter and keep the camera housing free.',
'Mock the LEDs on the shoes. Feed each lead through the enlarged slot. Fit the ear flanges with two M2 × 10 and nuts per ear. Verify the nut clears the light source and the shoe sits flat.',
'Attach the bezel to the open frame from inside with four M2 × 8. Feed the green loop out the rear slot. Seat the back with four M2 × 16. Leave the four TPU plugs off until the screws can be accessed and removed easily.'],
'Check that the dummy comes out without levering the mask, flexing the frame or pressing the display. Do not tighten bridges against real glass. The camera and button clearances still need a physical check.'),
('Prove service access','Marc','09   •   Acceptance','Record any failure against the object name and plate in Fit-log.csv. Keep the robot supported and disconnected. A successful pass is a reversible assembly of the dummy components.',[
'Mark all four beam screws. Check the rear idlers and axle nuts. Trial-fit the panels with two M2.5 × 8 per side only if the bosses engage. Apply removable tape to cosmetic discs after confirming service access.',
'Remove rear plugs, rear cover and front unit. Remove the dummy and verify no pad has shifted. Repeat once. Check ear leads and the rear slot for abrasion.',
'Support the head before removing the four collar screws. Disconnect the mock lead. Remove the lid, shelf and pack bridge. Verify the dummy comes out vertically and no support must be pried aside.',
'Log the first inaccessible screw, connector that will not pass, loose boss and any rocking at the four wheels. Photograph the assembled and opened states before changing geometry.'],
'Checks cover nominal CAD, not production tolerances. Pitch sampled −8° through +8° by 1°. Selected insertion paths sampled by 1 mm. No powered, endurance, tool torque or real printer tests have been performed.')]
template=Path('../V8.2/guide.py').read_text().split('s="""<!doctype')[1]
template='s="""<!doctype'+template.replace('range(7)','range(len(pages))').replace('marc82','marc84').replace('V8.2','V8.4').replace('Marc &nbsp; / &nbsp;','<a href="PlateManifest.csv">Plates</a> <a href="Hardware.csv">Hardware</a> <a href="Fit-log.csv">Log</a> ').replace('11pt/1.4','11.5pt/1.45').replace('nav{font-size:13px}','nav{font-size:12px}nav a{padding:3px}')
template=template.replace('range(len(pages))','range(len(pages))');exec(template)
notes=['Pilot strip and joint gauges. No supports in bores','Solid key sample. Match beam profile','Camera bumps up. Measure before using','Five walls. Solid modifiers on ends. See guide','Open top up. Support bearing pockets and shelves. Clear lead notch','Roof down. Support curved roof and nose. Inspect center boss','Keep bars flat. Check slots and pilot positions','Support bosses. Protect bearing journals and captured nut pockets','Axles vertical. Inspect bearing bores and rim nut seats','Use cosmetic side protection and removable support','Flexible fronts only. Check stretch fit','Inspect bearing bore and stop recesses','Check lip supports and mask seat','Protect black front. Remove burrs from opening','Support internal tabs. Check short driver access','Inspect vents and rear cable exit','Open base down. Keep diffuser hollow','Small plugs. Add brim if needed']
with open('PlateManifest.csv','w') as f,open('Fit-log.csv','w') as log:
 w=csv.writer(f);q=csv.writer(log);w.writerow(['File','Count','Material','Slice review']);q.writerow(['Plate','Part','Measured mm','Fit','Access','Notes'])
 for p in sorted(Path('plates').glob('*.3mf')):
  matches=[row for row in csv.DictReader(open('Print.csv')) if row['plate']==p.stem]
  w.writerow([str(p),len(matches),'PLA-CF' if 'PLA-CF' in p.name else p.stem.split('-')[-1],{0:'Check 623 fit, M3 ring, shim seat and board blank. Rocker dummy is a loose gauge only.',19:'Solid PETG at 0.10 mm. Sort by height.'}.get(int(p.stem[:2]),(notes+[''])[int(p.stem[:2])-1])])
  for r in matches:q.writerow([p.stem,r['part'],'','','',''])
