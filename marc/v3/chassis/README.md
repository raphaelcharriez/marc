# Marc V3.3 · Lower chassis fit prototype

![Assembled](Frame.png)

**Start unpowered.** This revision connects both V3.2 wheel modules to a shared frame. The new 6804 bearings provide a separate radial support path. The geometry has been checked in software. Neither the printed structure nor the shaft alignment has been load-tested. Keep the chassis on a support, leave out the phone and use an inert battery dummy. Do not energize the lift or run the V3.1 controller on this prototype.

[Blender assembly](Marc-3.3.blend) · [Full service view](Service.png) · [Pivot](Pivot.png) · [Battery access](Underneath.png) · [Budget](budget.csv)

## First print on the H3C

Start with [A-Fit](print/A-Fit.3mf). Use your installed printer and material profiles, millimetres and 100% scale. These are generic geometry-only 3MF files without printer settings. Try 0.16 mm layers with a 0.4 mm nozzle and four walls. Use the same rigid filament intended for the final carrier. Check first-layer flare. Keep faces flat and clean. A 6804 bearing is the only bought part needed to evaluate these two coupons.

With the small end notch at left and test features up, the three pockets run 32.06 / 32.16 / 32.26 mm from left to right. The three posts run 19.78 / 19.88 / 19.98 mm. The supplied carrier and boss use the middle values. Select a hand fit without shake or binding, pressing only on the race being fitted. Measure pocket and post in two directions. If the defaults fail, adjust the relevant radii in build.py and regenerate. Never scale the full mechanism to tune the bearing fit.

| File | Contents | Purpose |
|---|---|---|
| [B-Pivots](print/B-Pivots.3mf) | Two carriers, two bosses, two backers and two keepers | Left and right pivot stacks |
| [C-Deck](print/C-Deck.3mf) | Upper deck, cassette and two posts | Service access, electronics and front tie |
| [D-Rails](print/D-Rails.3mf) | One lower frame | Joins both sides around the hatch |
| [Print list](print-list.csv) | Individual STL sizes and quantities | Alternative to printing the layouts |

Use the V3.2 wheel STLs for two sets of 01–08. Omit the old 09 template. The complete archive contains the wheel kit in the adjacent module folder. The legacy 09 is present in its grouped layout, so select individual parts. The V3.2 gauge and V3.3 gauge check different bearings. Print colours are optional. Check overhangs in the slicer, particularly the horizontal screw pilots, underside strap channels and shallow counterbores. The thin backers and keepers need dimensional checks after cooling. No Bambu Studio slicing or physical printing was performed.

## Load path and pivot installation

![Pivot stack](Pivot.png)

From inboard to outboard the view shows the ST3215, metal horn, 12 backer, 10 carrier, 6804 bearing, 13 keeper, 11 boss and 01 wheel arm. Match L to L and R to R. The shorter distance from pivot to wheel is the front. The carrier's broader flat land is at the top. The nominal pivot is 28 mm behind the driven axle and 65 mm ahead of the free axle. The track remains 168 mm.

1. Inspect the supplied horn and rear case holes against the [Waveshare drawing](https://docs.waveshare.com/ST3215_Servo). Check the rear connector, the back boss, the central horn screw and actual horn standoff. The model allows 3 mm from the front servo face to the horn face. Only the rear pair of M2 case holes is used in this study. The case bolts provide a torque reaction, not a verified moment-rated mount.
2. Attach the servo case to 10 through the two deep holes. Set the output neutral using the appropriate servo setup procedure separately before final attachment. Leave the drive disconnected during fit checks. Seat 12 against the horn. Fit the 20 × 32 × 7 bearing from the outer face into 10, against its outer-race shoulder.
3. Install 13 over the outer race with five flush screws. The boss must pass through the keeper. Fit 11 from outside, flange toward arm 01. The 1 mm backer and the 2 mm flange touch only the inner race in the design. Check actual seal location. Both race stacks have nominal zero end play. If the keeper clamps the rotating parts or the boss rocks, stop and resize or shim. Do not use screw force to correct misalignment.
4. Attach 01 through the existing four holes on the 14 mm pitch circle, through 11 and 12 to the actual metal horn. Do this before installing wheels, while the heads are reachable. The stack needs about 11.9 mm of grip plus verified thread engagement. Do not reuse the short V3.2 horn screws. Turn the arm manually with the servo uncoupled first. Check coaxiality and shaft runout under incremental dummy load on a catch fixture.
5. The intended wheel load path is arm → flanged boss → inner race → rolling elements → outer race → carrier → deck and rails. The horn transmits torque. A single radial bearing does not establish adequate overturning stiffness. Verify axial play, fastener pull-out, case flex, static deflection and bearing drag before any powered trial. Some shaft loading can remain if alignment is poor.

## Frame and servicing

![Service view](Service.png)

1. Set the two 10 carriers between the upper deck and lower rails. The lower rail slots face the motors. Add the two 16 front posts. Dry-fit the six screws per plate. Pilot bores are 2.5 mm. Check fastener length against each blind hole before tightening. The printed sidewalls near the bearing seats are thin. Use a tapped or appropriately formed test joint. Do not force a screw through to the bearing.
2. Seat the S3 along the centreline under the deck. Position the IMU and driver at the two front pads. Insulate the underside and pass two nonconductive ties per board through the paired slots, with tie heads away from the pack. These are removable tie mounts. Connector locations and actual component heights need to be checked against the physical boards.
3. Route the two motor harnesses up through the paired side slots near the driven axle. Leave a protected flex loop per motor, restrained on both sides of the moving joint. Use the rear slots for servo leads. Keep high-current wiring away from the IMU and provide strain relief and edge protection. The round front hole is a proposed neck lead route. Check the actual six-pin motor connectors, bend radii, and that ties and leads cannot touch tyres or be pinched over the full arc. A final harness, converters, bus adapter, power switch and protection board are not modeled.
4. Fit the unpowered V3.2 wheel assemblies. The smooth covers and outboard support pins still have temporary retention. A positive mechanical retainer and the final axle hardware are required before running. Keep 01 clear of the keeper heads. The nominal gap there is only 0.65 mm.
5. Strap a 65 × 32 × 25 mm inert mock pack into 17 and route mock leads through its front notch. Slide it up through the 70 × 40 mm rail opening. Use the four flush fasteners and matching nuts. Allow access to the nuts before fitting the upper deck. Captive nut retention is still required for reliable repeated servicing. For removal support the tray, isolate and disconnect leads, undo the four screws and lower it vertically. The digital extraction assumes disconnected leads. Do not charge or enclose a live pack in this test fixture.

![Hatch](Underneath.png)

## Verification and limits

The model includes 97 solids. The interference tests in build.py flag overlap above 0.001 mm³. No static intersections were reported. Both sides were tested against fixed solids from −7° to +32° in 1° steps. The cassette and dummy pack were translated downward 0–80 mm in 1 mm increments. The three CSVs overlaps, sweep and removal contain only detected problems. No problems were recorded. Intended contact planes, tolerances, screw threads, cable runs, real connector exits, complete vibration behaviour and loads are outside these checks.

The minimum modeled cassette clearance is 4.41 mm and rail clearance 6.95 mm over the old V3.1 height and pitch trace. These are geometric replays on level ground, not dynamic simulation with the new masses. The hatch was raised by 3.5 mm after the first layout left 0.93 mm. Space between pack envelope and underside of S3 is only 1.6 mm. Confirm padding, tie thickness, insertion clearance and electrical isolation. The cosmetic enclosing shell, neck mounting interface and power electronics still need integration. Reweigh both axles before retuning braking or lift. This chassis replaces the old solid styling tub and does not bolt inside it.

## Costs

The [whole-robot estimate](budget.csv) excluding phone, tools and printer is $398.71 including $55 for tax, shipping and iteration. $209.71 is based on catalog references and $134 is allocated to unsourced parts and consumables. This assumes the [6804 quantity tier](https://jsbgreatbearings.com/product/6804-2rs-c3-emq-premium-rubber-seal-ball-bearing-abec-3-20x32x7-6804-2rs-6804rs/) and [one 624ZZ ten-pack](https://www.ebay.com/itm/162442914585). The two Adafruit controller pages showed out of stock when checked. Verify the servo variant and price. Custom axles, hardware minimums and full spools could push the total past the $400 ceiling. No purchase is implied.

## Rebuild

Keep the chassis and module directories adjacent, and rise/motion.csv one level above chassis in the rise directory. Run build.py then plates.py then budget.py in the chassis directory using Python 3.10, manifold3d 4.0.0 and NumPy 2.2.6. Run Blender 5.2 in background with -P view.py. These scripts overwrite generated files. The scene folder contains assembly-space solids, including hardware placeholders. Use print folders only for slicing.
