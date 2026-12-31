# Marc V8.7 • removable rocker cradle

**Dry fit only.** The same tub, battery, bearing, keyed beam and wheel rail serve both trial patterns. The tray replaces the two assumed case screws. Existing floor vents accept two underside strips and four bolts. No drilling. The split adapter replaces the right 11 boss, 12 backer and long horn screws as a set. Keep the V8.6 parts labeled separately.

[Blender assembly](Marc-V8.7.blend) · [Unsliced Bambu plate](00C-cradle-PETG.3mf) · [Print dimensions](Print.csv) · [Measurements](Fit.csv) · [CAD results](Checks.csv)

![Cradle with orange wrap envelopes and bearing](Cradle.png)

## What changes with a swap

| Change | Keep | Replace or verify |
|---|---|---|
| Identical servo | Tray and adapter | Release the center screw, slide the spline free and replace the servo. Renew bands as needed. |
| Different case within available space | Tub and clamp locations | Adjust cradle() stops, seat, nut pockets and wraps to actual case. Check both shafts, cable exit and shelf. |
| Different horn | Rail and bearing | Use matching hub and disc with the servo's own horn. Changing this set requires rail and pivot disassembly. |
| Different spline or installed height | Fixed axle location | Match the spline to a manufacturer-approved horn. Rework tray position or adapter stack and recheck bearing preload. |

The [C018 drawing](https://akizukidenshi.com/goodsaffix/STS3215-C018.pdf#page=6) informs the 45.23 × 32 × 24.73 case envelope, 12.5 offset and Ø5.9 shaft. Marc's axle is X28 Z0. The installed horn must bring the mating face to Y58.5. Both patterns assume a 3 mm mounted projection, four holes at 90° and a 19.2 mm disc. **P13 and P14 are hypothetical 13 and 14 mm pitch circle diameters.** Neither is confirmed for the [Amazon offer](https://www.amazon.com/dp/B0FKY4Z15R). Use the [seller checklist](../V8.6/README.md) and measure spline indexing relative to neutral. Do not force the horn into alignment.

## Print and inspect

1. After the existing Plate 00 calibration, open 00C in mm at 100% with seven separate objects. Use the top-level STLs as alternatives. The geometry folder contains scene assets only.
2. Starting profile for dry PETG and 0.4 mm nozzle — 0.16 mm layers, 0.20 first, four walls, solid small parts. Keep supplied orientations. Check bridges under the tray, blind holes and hub counterbores in preview. Clear any sag or elephant foot before gauging. No supports inside bores.
3. Check the tray against 47.01 × 24 × 10.8 mm. Inspect the thin floor over the reliefs. Check both clamp strips for flatness. Keep each 1 mm disc with its matching 9 mm hub. Mark 13 and 14 before removing them from the plate.
4. Measure the cooled hub pilot against the actual 6804. The Ø19.88 pilot has only 0.12 mm nominal diametral clearance in a Ø20 bore. Stop if it binds or rocks. The sample Ø2 mm holes represent fastener space. Use smooth gauge pins for alignment. No threads are modeled.

![Tray, case and bottom clamps separated for inspection](Tray.png)

## Supported bench assembly

Use a dummy case and inert pack first. Support the open tub with underside access. Never hang the chassis from the trial mount.

1. Trap four M3 hex nuts (modeled 5.47 across flats × 2.4 thick) in the top pockets before placing the case. Confirm none sit proud. Seat the case against the stops. The orange loops reserve two 2.5 mm wide, roughly 0.6 mm thick wraps at Y27 and 39. For a stationary mockup use removable tape in the channels. Actual closures, bend radius and tension are unresolved. Keep the top below the shelf at Z14.
2. Locate the tray over the slots at X25 and 55, Y21 and 33. From underneath, place one 13 × 20 × 1.6 strip under each pair. Start four M3 × 8 pan screws by hand. Check for protrusion into the servo, nut engagement, strip bending, floor deflection and sliding. The modeled heads extend 3.8 below the floor. Check underside clearance and vents. No torque specification has been established.
3. Align the matched disc on the inboard bearing face and the hub through the bearing from outside. The orange horn is a proxy. Align its holes with the diagonal holes through both printed parts. The four recessed drive screw proxies are M2 × 10 with Ø4 × 1.6 heads. They project 2 mm into the horn. Check the actual fastener type and depth separately.
4. Align the rail on the four cardinal holes on the fixed 14 mm circle. M2 × 8 rail screw proxies reach 6.1 mm into the hub. Verify the center retainer and driver path separately. The center screw, spline teeth and real threads are omitted. Do not drive machine screws into the printed gauge holes.
5. Check free bearing rotation and a supported ±8° sweep with the actuator disengaged. Check that the bands do not touch the shelf, rotating parts or connectors. Record dimensions locally using the blank worksheet.

![Four rail screw proxies and four staggered drive screws with the split adapter](Adapter.png)

## Removing the same servo

1. Disconnect power and support the rails and horn. Remove the head and neck assembly, lid and electronics deck. Disconnect the bus and park the cables outside the opening. The battery envelope remains in place in CAD. Use an inert pack for the physical trial.
2. Remove the right cover and outer shell for center access. Verify the actual center driver fits through the rail. Remove the center retainer and support the horn on the bearing side. Leave rail and adapter screws in place for a same-pattern trial.
3. Support the tray, remove the four underside screws and collect both strips. Keep loose nuts away from electronics. Slide the tray **6 mm away from the right wheel toward the center**, then lift **41 mm**. A 4 mm slide caught the shaft on the upper lip. Stop if the spline resists or the harness snags.
4. Reverse the path with the replacement. Check neutral indexing, free rotation, seat height and the absence of axial load before closing. If changing the adapter, support and separate the right rail first, then remove the diagonal drive screws and separate the two halves at the bearing. Follow V8.6 head-last access order.

## Limits and reproduction

The tray relies on friction at a 1.2 mm vented floor. The bars, wrap retention and unthreaded prototype hub are unqualified for rocker torque. Before motion, design positive anti-slip retention, validate the floor and use a verified threaded load path such as a machined hub. Recheck cooling, electrical compatibility, bearing capture and real fastener engagement. The C018 order and structural print holds remain in effect.

Run extract.py in Blender background mode, then build.py here with V8.4 on PYTHONPATH plus NumPy and manifold3d. Run scene.py with the V8.6 blend open. The saved P14 assembly was reopened and checked for inherited vertex positions and replacement bounds.

Each pattern had 54,991 pair checks including bounding-box eliminations and 1° pitch steps. P14 removal used 54 positions (0.5 mm slide steps then 1 mm lift steps) and 51,840 pair checks. Center and bottom driver cylinders added 1,223 checks. No tested overlap exceeded 0.001 mm³. The removal model excludes top assemblies, unplugged harnesses, bus plug and tray fasteners. Nuts are assumed retained within the tray. Accessory removal, alternate servo extraction, tolerances, cable flexibility, center screw release, assembly forces and strength remain untested.
