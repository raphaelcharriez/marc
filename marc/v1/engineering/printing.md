# Printing, opening and assembly

## First print · latch fit

Print [socket](socket.stl) and [0.25 mm lid](lid_0.25.stl) as exported, millimetres, wide faces down. Flip the lid over to insert. A 24 mm diameter test piece reproduces a locating lip. The central 3 mm through-hole accepts an M2.5 machine screw and nut for clamping. Try [0.15](lid_0.15.stl) for less play or [0.35](lid_0.35.stl) if it binds. Values are clearance per side. Open and reassemble ten times. Pick the smallest clearance that releases by hand without whitening. This tests lip fit, not insert strength or full-size warping. [Generator](coupons.py) checks paired mesh edges and positive volume.

Starting FDM settings for a 0.4 mm nozzle are 0.2 mm layers, four walls, five top and bottom layers, 25% infill. Test PETG before committing to body parts. Use separate frosted diffusers. Start shell walls at 2 mm with ribs at mounting points. Make a separate boss test using the insert maker's bore and depth. Install threaded inserts with the electronics removed. Use metal bearings and shafts for loads.

## Packaging checks before CAD

The Blender skin is solid and contains overlapping parts. Rebuild it around measured components. Never slice the complete scene as one object.

| Reference envelope | Check |
|---|---|
| Head ≤176 wide × 76 deep × 94 high, ears extra | 144 mm phone leaves at most 16 mm each end before walls, corner radii and USB plug. Test an actual right-angle plug in a card template. Route behind the phone or charge with the cover open if tight. |
| Chassis ≤124 wide × 102 long × 46 high | Lay out a full-size battery, boards, servo and wire bends. Curved ends reduce space. Move development boards off-board for early trials. |
| Wheel centres 168 apart across, 111 along, tyre width 19 | Inner tyre edge at 74.5 mm from centre, body extends to 62. Only 12.5 mm nominal gap. |
| Wheel bar cover 12 thick, centred 17 outboard of wheel | Its inner face is 11 mm outboard. The model's 11.8 mm hub cap extent overlaps this by 0.8 mm nominally. Recess the inner face and leave running clearance. A motor plus encoder cannot be assumed to fit inside this cover. |

**Drive packaging study** — Start with a flat fixture and motors mounted inboard beside the front wheels, bars pinned. For lifting, test a chassis-mounted motor driving through a shaft concentric with a hollow bar pivot and a toothed belt to the front hub. The lift servo turns the pivot sleeve separately. This avoids moving motor wires but couples bar movement into wheel speed. Model that coupling before lifting. Alternatively use a compact bar-mounted gearmotor with a protected flex loop if a measured module fits. Bench wiring J7/J8 assumes the latter. Either layout may need extra internal width.

## Proposed part splits

| Module | Print and close | Service |
|---|---|---|
| Head | Face bezel, padded slide-in tray and rear cap. Two upper locating tabs, two underside M2.5 screws into inserts. Print the cap rim down and test the crown for bridging. | Undo lower screws, tip rear out, slide off tabs, disconnect the short plug, pull the tray by a fabric tab. Keep pressure off screen, battery and buttons. |
| Ears | Two translucent hollow domes, start with 1.2 mm walls. Print open end down. Seat each flange inside the head with a removable two-screw LED plate. | Disconnect the ear harness and remove plate. Try 8–12 mm LED spacing from the diffuser. Add opaque partitions against light leaks. |
| Neck | Metal bearing carries the head. Use an indexed slide rail and captive retaining screw on the rotating plate. Contacts only carry current. | Kill power, release retention, slide head off. Limit yaw to ±25° initially. Fit stops outside software travel and check the wire loop at both ends. |
| Body | Structural tray with removable underside hatch, tongue on one edge, two captive screws opposite. Strap pack to tray, never to lid. | Support upright in a cradle, switch off, open hatch, unplug pack first. Keep fuse accessible. |
| Bars ×2 | Inner carrier takes bearings, smooth outer cap locates on a shallow lip. Fasten from the inside. Use a separate rear axle cartridge for experiments. | Remove module at pivot with wiring unplugged, undo inner screws, lift off cover. Do not preload wheel bearings with the cosmetic cap. |

## Assembly sequence

1. Dry-fit inserts, lid lips, bearings and axle spacers. Spin every wheel unloaded. Mark left/right and forward.
2. Build one wheel module, verify radial and axial clearance, mirror it. Install pivot locks before adding ballast. Leave lift servos out.
3. Install the physical cutoff and protected wiring. Check polarity, continuity and absence of shorts unpowered. Power one branch at a time on the bench.
4. Bolt IMU to chassis, connect drive, verify encoder signs on blocks. Stop and isolate power before correcting wiring.
5. Fit the dummy head matching measured mass and centre. Test driving and steering in a clear floor area at walking-crawl speed. Keep hands away from wheels.
6. Assemble ear plates, C3, bezel and padded phone tray separately. Check front camera, ambient/proximity sensors, microphone and speaker paths. Run the face app and monitor temperature.
7. Install bearing, yaw linkage, hard stops and strain relief. Fit the head, turn manually with servo disengaged and check contact continuity. Exercise under power with current limits.
8. Only after clearance and steering tests, fit lift hardware on a supporting stand. Sweep slowly with dummy mass. Check head yaw, both wheel bars, pinch gaps and wiring together. Reverse the steps for service after isolation.
