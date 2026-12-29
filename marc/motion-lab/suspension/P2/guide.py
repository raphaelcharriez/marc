from pathlib import Path
p=Path('../P1/README.md').read_text()
s=Path('../S11/README.md').read_text()
p=p[p.index('## Purchase list'):p.index('## Print and measure')]
p=p.replace('1 + 3','1 + 1').replace('Short front axle, long rear axle and two bridge bolts','Short front axle, long rear axle').replace('| 4 | [M3 nylon','| 2 | [M3 nylon').replace('for both axles and bridge','for both axles')
p='\n'.join(x for x in p.splitlines() if 'Vise tab' not in x)
Path('Parts.md').write_text('# Marc P2 | One right side\n\n'+s[s.index('## Buy'):s.index('Known subtotal')].replace('Optional 1','1').replace('Only needed to try the pivot fit.','Required for rocker integration.')+'\n'+p+"""

## Additional items for P2

* One [Waveshare ST3215](https://docs.waveshare.com/ST3215_Servo) with the 19.2 mm horn, matching center retainer, bus lead and [Bus Servo Adapter A](https://docs.waveshare.com/ST3215_Servo/Serial-Debugging-Tool-Use). Verify the voltage variant printed on the unit.
* Four M3 brass heat-set inserts for 5 mm length, CAD envelope 4 mm OD. Compare actual insert drawing and coupon before cutting plastic. Two M3 × 6 and two M3 × 8 low button-head screws. Maximum head 5.7 mm across and 1.65 mm tall in this study.
* Four M2 × 14 pan heads for the horn, envelope Ø4 × 1.6. Two M2 × 5 pan heads for the case, same envelope. These are fit targets conditional on the physical thread size and usable depth. The drawing calls out case threads but does not establish usable horn thread depth. The horn must accept the required fasteners with adequate engagement. Do not drill or force the supplied horn.
* Five nominal M2 flat-head keeper fasteners into the 1.7 mm pilots. Check pilot and screw compatibility on scrap first. Use a head within Ø4.3 mm, flush with the keeper. Only the heads are clearance modeled. Verify the depth of each hole before selecting length.
* Four M4 through fasteners and washers to match your rigid test support. Top plate has Ø4.6 mm holes on a 41 × 15 mm rectangle. Support it above both wheels with room under the motor, bus connector and guides.

No purchase or physical verification. The supplier listings do not guarantee checkout stock. Pricing for the entire robot remains unresolved.
""")
p=Path('../P1/README.md').read_text()
Path('Drive.md').write_text('# P2 wheel subassembly\n\n'+p[p.index('3. **03-Spacer'):p.index('## Assembly')].split('Use metal')[0].split('3. **')[0]+'Use metal'+p.split('Use metal')[1].split('## Assembly')[0]+p[p.index('2. Seat the motor'):p.index('6. Assemble the idler')]+"""
6. Fit the rear bearings around the 9 mm spacer. Put one 2 mm spacer outside each bearing and pass the 30.8 mm sleeve through the axle stack. Align the front bearing with its pocket. Secure the rear with one M3 × 40 from outside and a 4 mm long rear collar and nylon locknut inside. Close the outboard plate with the two short M3 × 8 bridge screws into the outer inserts. Check the rear wheel spins freely and both axles have threads beyond the nylon. Confirm zero contact with the front support bolt. Do not force the gearbox backwards.
7. Suspend the assembly securely by the P2 top plate with drive wheels clear, servo held in a mechanically supported neutral pose, power disconnected at the servo. Use a clear guard and keep the cover off for testing. Do not use the P1 vise tab.
""" +p[p.index('## First motor test'):p.index('## Validation scope')])
