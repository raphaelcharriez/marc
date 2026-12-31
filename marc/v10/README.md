# Marc V10 • First office visit

[First order by supplier](First-Order.md) · [Full worksheet](Order.csv)

Print **01 and 02 only**. Leave cells disconnected. The 26 files in Phase2-HOLD are engineering candidates. File numbers give the queue order and P numbers identify parts across revisions. Use [Print.csv](Print.csv) to map them.

![Fit plate components](Fit.png)

## Pack and print

Bring the bare base Galaxy S22, its USB-C cable, calipers, marker, a flat reference, M2 and M3 machine screws and hand drivers, one 623ZZ bearing, a 25 × 35 × 0.5 mm shim and ordinary PETG. Borrow small hardware if available. Mark missing tests pending. No battery or servo needed to print these two plates.

1. Extract the ZIP. In Bambu Studio select the actual printer and build plate. Import the Phase1 files separately as millimeter geometry. Keep objects separate and their supplied orientations. Center the group at 100%. Never auto-scale. Use dry plain PETG with the spool and plate presets. For a 0.4 mm nozzle start with 0.20 mm first layer, 0.16 mm subsequent layers, four walls, five top and bottom layers, 15% gyroid, 40 mm/s outer wall, 20 mm/s first layer, zero XY/hole correction, no supports, no brim. Check plate temperature and nozzle temperature against the actual spool. Preview the tiny ring and each first layer. Time and material depend on slicing.
2. Print 01 first. Cool completely. Measure twice off the first-layer flare. P001 is 16 × 4 with a 10.10 mm bore. The 10 × 4 bearing should seat squarely by hand without rocking or cracking. P002 is 5.20 OD × 3.25 ID × 2 mm. Slip it over M3, press against the bearing inner race and check free spin versus unloaded. Reject shield contact or crushed edges. Do not clamp the outer race.
3. P003 has a 35.6 mm pocket, 1.5 deep and 24 through. Check the shim sits flat. On P006 start at the notched end. The eight holes measure 1.64, 1.72, 1.80, 2.48, 2.56, 2.64, 3.40 and 2.44 mm nominal. Try M2 in the second and M3 in the fifth by hand. Reject cracking, stripping or bottoming. Record alternatives and material. Recheck pilots in PLA before using PLA bosses.
4. Print 02 flat, screen down. Compare body 146 × 70.6 × 7.6 mm and overall gauge 146 × 71.6 × 11.6 including keys and island. Mark USB opposite the cameras. Compare camera, keys and actual plug. The head clears a 13 × 8 mm plug body over 46 mm at neutral yaw in CAD. Verify insertion without screw removal on the physical head before installing the phone.
5. Save a local copy of Record.csv plus photos. Investigate discrepancies above 0.20 mm as a review trigger. Functional interference always stops that group. Never force a fit.

## Phase 2 gates

* 03–09 and 16–19 require **both actual KBT pack and C018 with horn**. Measure wrap, lead exit, mated connector, retention, shaft, bolt circles and horn stack. Also resolve every open electrical and packaging item in Engineering.md. No older tub or pack bridge belongs here.
* 10–15 and 27–28 need actual bearings, M3 axle stack, motor, hub and wire exit verified. Repeat free-spin check under incremental hand preload. Check four M2 × 8 pan screws in the revised covers and outer frames before closing.
* 20–26 require actual MG90S, S22, plug and horn checks. The round horn test failed at 10 mm. Do not release the neck until the real interface clears.
* Materials for later trials are PETG for wheels, shells, shelf and head, TPU for tires and plugs, PLA for tub, saddle and beam. Review each part orientation, supports and clearances before slicing. Print the saddle separately from the shelf if changing material.

See [Engineering](Engineering.md), [Order](Order.csv), [Fasteners](Hardware.csv) and [CAD checks](Checks.csv). No energized assembly is released.
