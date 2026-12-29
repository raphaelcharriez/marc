from pathlib import Path
p=Path('book.py')
s=Path('../V8.3/book.py').read_text().replace('V8.3','V8.4').replace('marc83','marc84').replace('01–03','00–03').replace('This is the first full set of robot plates.','00 and 19 are new. Replace plates 06, 07, both 08, both 09 and 12 together.').replace('on the same','on the same')
a=s.index("'Place a 624")
b=s.index("('Join the rocker",a)
s=s[:a]+"""'Before closing the core, install the axle head and 1 mm seat from inside. Keep the two sides labelled. Follow the next page for the complete stack.',
'Check the side bridge does not pull the inner and outer plates out of parallel. Verify driver clearance before installing cosmetic panels.'],
'Do not mix generations. The previous 624 bearings and brass sleeves do not fit the new wheel seats. Both sides use M3 fasteners.'),
('Build the 623 axles','Axle','02A   •   Plates 00 and 19','The rear stack is shown separated. The two large discs are 623ZZ bearings. Print the ten smaller spacer parts on plate 19 flat on their ends. Use solid PETG, 0.10 mm layers and no internal supports. Sort by measured height.',[
'Check plate 00 first. A real 623ZZ should seat squarely in the 10.10 mm test ring. Verify the actual M3 screw passes through the 3 mm bearing by hand. Reject tight threads, excess play or shield contact.',
'Driven side, inside to outside · M3 × 16 head, 1 mm printed washer, one 623ZZ inside the core, 2 mm printed spacer, outer plate and nylon locknut. Install the bearing from the outside. Do not press through its inner race.',
'Rear, from tub outward · locknut, existing printed collar, inner rail, 2 mm spacer, 623ZZ, 11 mm spacer between bearings, 623ZZ, 2 mm spacer, outer plate, M3 × 40 head. Insert the center spacer before the second bearing.',
'Use the loose bolt as an alignment guide. Check the rear wheel turns independently and both bearings sit flat with no end float. Do not use tightening force to close gaps.'],
'The front captured length is 1 + 4 + 2 + 4 = 11 mm. The rear is 4 + 4 + 2 + 4 + 11 + 4 + 2 + 4 = 35 mm. Each bolt leaves 5 mm for its nut. Printed rings and threaded shanks need bench verification.'),
""" + s[b:]
s=s.replace("R · Offer the unplugged servo in the open tub.","R · Use the loose plate 00 dummy to check space. Do not attach a load to this proxy. For a future servo,").replace('servo, Verify','servo, verify')
s=s.replace('Feather center is (+2, −21)','S3-Zero center is (+1, −21)').replace('The Feather allocation uses a 52.3 × 22.7 × 7.2 mm envelope without headers.','The small board allocation uses a 23.5 × 18 × 6.5 mm envelope without headers.').replace('Use off-board slots','Use paired slots')
s=s.replace("('Route before closing'", """('Adjust the ESP32 mount','Shelf','05A   •   Plate 07','The shelf has four sliding strap slots on two parallel rows. Work with the removable shelf out of the robot. The cyan block is the controller clearance envelope. Use the plate 00 rectangle to test placement.',[
'Put an insulating pad on the solid landing between the slots. The two 23 × 2 mm slot pairs are centered at X 21 and 49, Y −34.5 and −7.5 mm in robot coordinates.',
'Thread two thin removable ties across the short dimension, with the heads clear of the board and lid. On the small blank start at X 28 and 42. Move each tie along its slots until it avoids the USB connector, buttons, antenna and parts.',
'Keep the flat underside of each strap below 1 mm thick. The shelf has only 1.6 mm nominal space above the servo. Check the underside before fastening. Do not tie across exposed components.',
'For the previous Feather try X 17 and 53, centered at X 36. Recheck pins, USB and lid. Different boards require different pin assignments and firmware.'],
'The slot positions are adjustable. The 27 mm row spacing is fixed. Avoid fitted headers. Tie heads and the actual USB plug were not modeled. Remove the lid for programming if necessary.'),
('Route before closing'""")
s=s.replace("('Fasten the lid and neck'", """('Set the stationary washer','Washer','07A   •   Plates 00, 06 and 12','The bottom silver ring sits inside the revised lid. The top ring is the 6805 bearing. Between them is the new white spindle with a shallow flange. The washer now supports the stationary spindle instead of rubbing against moving bearing parts.',[
'Measure the shim kit with calipers. Select one flat 25 mm ID × 35 mm OD × 0.50 mm washer. Do not stack thinner pieces. Confirm it enters the 35.6 mm test pocket and the spindle pilot enters without force.',
'Clear the recess and support debris. Place the shim in the lid first. Point the short 24.5 mm pilot down. The 27.9 mm flange should rest evenly on the shim.',
'Align both M2 underside screws. Snug evenly while supporting the spindle. Stop if the shim buckles or the spindle rocks. Check that the flange top sits 0.45 mm above the lid.',
'Add the bearing and collar only after checking the height. There should be no contact between the stationary shim and the moving assembly.'],
'Nominal pilot clearance above the floor is 0.05 mm. Print the spindle at fine resolution and check the actual seating surfaces. Never use the previous flat spindle with this lid.'),
('Fasten the lid and neck'""")
s=s.replace('Place the spindle on the reinforced center pad. Use two M2 × 8 from below.','With the washer and spindle installed, check both M2 × 8 screws from below.').replace('Place the 0.45 mm purchased thrust shim, 6805 bearing','Place the 6805 bearing')
s=s.replace("notes[int(p.stem[:2])-1]","{0:'Check 623 fit, M3 ring, shim seat and board blank. Rocker dummy is a loose gauge only.',19:'Solid PETG at 0.10 mm. Sort by height.'}.get(int(p.stem[:2]),(notes+[''])[int(p.stem[:2])-1])")
s=s.replace("exec(template)","template=template.replace('range(len(pages))','range(len(pages))');exec(template)")
p.write_text(s)
