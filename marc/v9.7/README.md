# Marc V9.7 · Stock battery fit study

[Blender assembly](Marc-V9.7.blend) · [Cost worksheet](Order.csv) · [Sweep](Sweep.csv) · [Fit log](checks.txt)

![Installed cutaway](Bay.png)
![Lift sequence with upper assembly removed](Lift.png)

Blue is the bare 73 × 56 × 20 mm envelope of the [KBT-12-26A](https://www.kbt18650battery.com/products/kbt-12v-2600mah-rechargeable-li-ion-battery-dc5521-male-connector-replacement-battery-pack-with-charger-compatible-with-12v-device-rc-car-boat-robot-diy-led-light-strip-cctv-camera). Orange carries the two near-side shelf and lid screw pairs. Green reserves regulator space. The outer panels, phone head, wheel modules and V9.2 beam stay in place. The new tub replaces the old cradle with a raised floor, stops, two saddle posts and left encoder relief. The rocker signal lead moves above the pack. The old battery bridge and mock power lead are deleted.

## Office trial • inert PLA only

1. Keep V9.3 as the dry-build baseline. For a separate trial import [33](33-Saddle-Dummy-PLA.3mf) and [32](32-Tub-PLA.3mf) as geometry in Bambu Studio at 100%. Check [dimensions](Print.csv), choose the actual printer and PLA profile, preview bridges and supports. Start with 0.20 mm layers for a 0.4 mm nozzle. Measure the dummy and check the saddle pilots on scrap before printing the tub.
2. With head, neck mechanism, lid and shelf removed, park logic, motor and rocker leads outside the opening. Lower the dummy flat. Check the nominal 0.5 mm per side allowance, floor support and lead exit with a mock cable. Record actual clearance on each side. Stop for binding.
3. Install the saddle with its finger toward the center. Trial two M3 × 8 low heads into 2.56 mm printed pilots. Check engagement and cracking. There is 1.6 mm nominal above the dummy. Verify the four original screw locations, no contact through the saddle, then refit wiring, shelf, neck, lid and head. Check for rattle and pinching. Retention padding and dynamic restraint remain open.
4. Move the unloaded rocker by hand through the intended range with power disconnected. Record first contact and wire tension. Reverse assembly to remove the dummy. This is bench access. Do not install a live pack.

## What passed in CAD

At neutral yaw the five revised solids cleared fixed running gear at 49 angles from −12° to +12° in 0.5° increments (report threshold 0.01 mm³). The first tub fouled the left encoder from +10° before relief. The header-only sweep records no remaining hits. Neutral checks show screw thread/pilot and bus mating overlaps. Pack and saddle lift separately through 60 mm at 1 mm intervals after the removals in [build.py](build.py). No continuous clearance guarantee, tool study, physical fit, loaded torque or motion test. Weigh the pack and recheck balance and servo current before replaying Kick up.

## Purchase hold

KBT lists $23.99 with charger and conflicting availability. Its 8 A discharge and 6 A protection figures need clarification, as do individual cell cutoffs. Confirm the actual wrapped size, lead exit, DC5521 polarity and mated current rating. The cable, socket, switch and fuse holder still need physical placement. The inherited fuse is only a candidate. Verify protection coordination, peak loads and thermal performance before powering. Keep the pack intact.

Inherited estimates plus KBT, removing the old pack and XT30 lead, total $377.84 before open lines. At [NYC's illustrative 8.875%](https://portal.311.nyc.gov/article/?kanumber=KA-01675) that is $411.37. With office M3 × 14, 22 and 40 screws and both specified wire types on hand, $348.46 becomes $379.39. Keep all remaining costs including shipping within $18.93 pretax at that rate. Confirm every blank in Order.csv and actual checkout prices. Owned S22 and standalone workshop equipment excluded.

Rebuild here with the V9.2 Python dependencies and PYTHONPATH=../v9.2:../v8/V8.4. Run layout via python build.py > checks.txt, then python plates.py and python budget.py. Run Blender in background with ../v9.2/Marc-V9.2.blend and -P scene.py.
