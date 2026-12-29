# Marc P1 | Powered wheel bench module

One front wheel is driven. The rear wheel is a passive idler. The vise tab occupies the rocker horn holes while testing, so the suspension, servo and cosmetic cover stay off. The parts retain Marc’s 111 mm wheelbase and 68 mm nominal diameter. P1 replaces the former transfer blank, pin pad, axle and bridge. Keep these plates together.

![Bench assembly](assembled.png)

## Purchase list for one side

| Qty | Part | Fit information |
|---|---|---|
| 1 | [Pololu 5142](https://www.pololu.com/product/5142/specs) | 210.59:1 MP 6 V with rear encoder, 100 rpm unloaded at 6 V |
| 1 | [Pololu 4763](https://www.pololu.com/product/4763) | 30 cm motor-specific 6-pin cable |
| 1 | [Pololu 1079](https://www.pololu.com/product/1079) | One of two 3 mm hubs. Includes set screw and key |
| 1 | [Pololu 2130](https://www.pololu.com/product/2130) | DRV8833 carrier, use channel A |
| 3 | [624ZZ](https://vxb.com/products/mr624-zz-ball-bearing-double-shielded-bore-di) | 4 × 13 × 5 mm, one front and two rear |
| 1 each | [K&S 9822](https://ksmetals.com/products/br45mm-4) and [9823](https://ksmetals.com/products/br45mm-5) | 4 and 5 mm OD brass tubes, 0.45 wall. Reuse leftovers from S1.1 |
| 2 | [M1.6 × 3 Phillips pan](https://accu-components.com/us/phillips-pan-head-screws/65361-SIP-M1-6-3-A2) | Motor face. Check actual engagement before tightening |
| 4 | [#2-56 × 5/16 pan](https://boltdepot.com/Product-Details?product=21971) | Disc to hub only |
| 4 each | [M3 × 14 socket cap](https://boltdepot.com/Product-Details?product=24894) and [M3 plain nuts](https://boltdepot.com/Product-Details?product=4783) | Wheel to disc, 5.5 across flats |
| 1 + 3 | [M3 × 16 socket cap](https://boltdepot.com/Product-Details?product=22472) and [M3 × 40 socket caps](https://boltdepot.com/Product-Details?product=22477) | Short front axle, long rear axle and two bridge bolts |
| 4 | [M3 nylon insert nuts](https://boltdepot.com/Product-Details?product=4792) | 4 mm max height, for both axles and bridge |
| 4 each | [M2 × 10 pan](https://boltdepot.com/Product-Details?product=17850) and M2 × 0.4 nuts | Vise tab. Nut maximum 4 mm across flats and 2.6 mm high |
| 1 set | Bench supplies | Adjustable current-limited supply, cutoff, momentary (ON)-OFF-(ON) SPDT switch, leads, insulated connections, vise, calipers, small saw, file and drivers. Optional two-channel logic analyzer |

Supplier examples, availability and shipping unconfirmed. The [hub drawing](https://www.pololu.com/file/0J159/1079-3mm-2-56-hub-dimensions.pdf) gives a 6.35 mm radius. The [motor drawing, first page](https://www.pololu.com/file/0J949/micro-metal-gearmotors-dimensions.pdf) shows 9 mm mounting pitch. The [motor datasheet](https://www.pololu.com/file/0J1487/pololu-micro-metal-gearmotors-rev-6-2.pdf) covers cable colors and loading.

## Print and measure

These are generic 3MF geometry plates. Use 100% scale in mm. Select the actual printer and filament. Start rigid trials with PETG, 0.16 mm layers and four walls. Inspect bridged recesses and both bearing pocket roofs, adding removable support where needed. Remove support and elephant foot before measuring. The nominal seats are slip fits. Actual print tolerances determine retention.

1. **00-Fit** includes the actual drive disc and a gauge. With the hex pocket at right the bearing seats are 13.05, 13.15 and 13.25 mm left to right. The wheel uses 13.15. Verify a snug fit by hand, the 4.30 sleeve bore, M3 pocket and actual hub screw pattern. Stop if a bearing rocks or binds. Do not scale the entire module.
2. **01-Rigid** includes both wheel bodies, both long plates, solid bridge, vise tab and three collars. The rear wheel runs on rigid material to keep turning friction low. Identify the rear collar by its larger diameter. **02-Tread** is the keyed front tire only. Use firm TPU. Check for slip, axial walking and rubbing. The tread has no independent axial retainer, so keep this test unloaded.
3. **03-Spacer-gauges** is optional for checking lengths. Use metal for the rotating assembly. Cut Ø4 tube to 10.85 and 30.80 mm. Fit to the actual plate stack, with tube ends slightly below the clamp faces. CAD represents a polished 3.98 mm OD. Check the nominal 4 mm stock in all bearings and pass each screw through before cutting. Deburr and polish or replace any binding stock. Cut Ø5 tube into three 2 mm spacers and one 9 mm spacer. The 4.10 nominal ID fits over the smaller tube. Square the ends, measure the actual inner-race spacing and adjust the 9 mm piece to match. Verify the tube ends bear on the flat inner races and clear the shields.

## Assembly with power disconnected

![Partial drive breakdown](spread.png)

1. Bolt the vise tab behind 01 using the four holes around the pivot, screw heads recessed on the wheel side. The long free end is the clamping surface. Use a vise with soft jaws. Confirm both wheels and the motor clear the jaws.
2. Seat the motor in the shallow rectangular pocket from behind. The two M1.6 screws enter from the wheel side. The nominal 2 mm land gives 1 mm engagement. Check actual usable thread depth, head clearance and free motor rotation before tightening. Keep the connector clear and strain relieve the lead on the stationary tab.
3. Install the hub before the disc. Aim for 1.5 mm between wheel-side plate face and hub back. Align the set screw with the shaft flat. Check that the screw lands fully on the flat and the shaft passes far enough into the hub. Confirm no thrust on the gearbox. Mark hub and shaft for slip detection.
4. Seat four M3 plain nuts in the recessed back of the disc. The hex pockets face the motor. Install the four #2-56 screws from outside into the metal hub. Nominal thread engagement is 3.94 mm. Check for bottoming, wobble and clearance behind the disc. Hold the hub while tightening. Mount the tire on the keyed core, then secure the core to the disc using four M3 × 14 screws on the 29 mm circle. Ensure heads are fully recessed. Mark the screws and nuts for inspection.
5. Preassemble the front axle on plate 02 before joining the plates. From motor side outward the stack is M3 × 16 socket head, front bearing, 2 mm face spacer, outer plate and M3 locknut. The short Ø4 sleeve passes through the bearing, spacer and plate. Hold the head with a hex key while tightening. Confirm outer race rotation, nylon engagement and a visible thread beyond the locknut. The head faces into the wheel cavity with only nominal clearance. Dry-fit the outer plate without force. If the outer race will not enter smoothly, correct the fit before joining. Never press through the inner race to install the outer race.
6. Assemble the idler with a bearing in each face and the 9 mm spacer between inner races. Place a 2 mm spacer between each bearing and its adjacent plate. Slide the 30.8 mm sleeve through the entire stack. Align the bridge and front bearing while closing the plates. Insert three M3 × 40 screws from the outside. Use the wide 4 mm long collar at the rear axle and two narrow 6.2 mm collars in the recessed bridge positions, all under the inboard locknuts. Confirm the nylon engages and threads project. Check the rear spins freely after tightening. Resolve binding by correcting the stack length.
7. With no power, turn the rear wheel and check endplay. Check the front gently without forcing the reduction gearbox backwards. Verify no hardware touches the tread, plate, hub or shield. Hold the module by the tab with both wheels off the bench. Keep the cover off. Use eye protection and a clear guard for the first run. Keep hands and leads away from the wheel.

## First motor test

![Bench wiring](wiring.svg)

Use Pololu 4763 colors only. Connect regulated 3.3 V to VIN through the cutoff, supply negative to GND. Red M1 to AOUT1 and black M2 to AOUT2. Black is a switched motor lead. Green to ground, blue to 3.3 V, yellow A and white B to optional logic inputs referenced to supply ground. Insulate unused outputs individually. Connect the spring-return switch common to switched 3.3 V and throws to AIN1 and AIN2. Leave SLP open on this carrier. It has a pull-up and the input pins have pull-downs. See [carrier pinout](https://www.pololu.com/product/2130) and [TI truth table](https://www.ti.com/lit/ds/symlink/drv8833.pdf).

* First test the motor alone, then repeat with the assembled wheel. With the supply disabled, set 3.3 V and an initial 0.15 A supply limit. Confirm switch center and cutoff operation. Enable power and tap one direction briefly. If it fails to start or stays at the limit, release immediately and disconnect. Check alignment and friction. Do not hold it stalled or increase current to overcome a jam.
* Let it coast to a stop before reversing. Try a one-second pulse each way. Disconnect before inspecting the set screw, fasteners, sleeve position, tire migration, gearbox warmth and runout. Stop for scraping, chatter, slipping or drift of witness marks. Record the results in bench.csv. Do not test on the floor.
* The supply limit is a bench precaution. The unmodified carrier does not regulate winding current. The manufacturer lists 0.67 A extrapolated stall current at 6 V and recommends staying around or below 25% of stall current for normal operation. This test is unloaded and uses a lower voltage. Do not infer a loaded current rating from it.
* Encoder check with all four quadrature edges gives about 2527 counts per wheel turn (12 × 210.59). One rising edge of A alone gives about 632. Direction should reverse. Compare counted rotations with a witness mark and check the unloaded current against the motor-only run.

## Validation scope

checks.csv covers static modeled solids and each wheel against stationary geometry at 5° increments. Intersection reporting threshold is 0.002 mm³. Bearing surfaces and threads use envelopes. The bridge is fixed. Fastener tolerances, actual shaft flat, set-screw protrusion, soft tire distortion, cable bends and axle preload require physical inspection. The cover, rocker servo, pivots and suspension were excluded. P1 does not yet qualify a loaded or unattended module. Source scripts depend on Marc's existing V3 and V4 CAD directories. Run drive.py followed by check.py from the P1 folder using NumPy and manifold3d. Run render.py with Blender.
