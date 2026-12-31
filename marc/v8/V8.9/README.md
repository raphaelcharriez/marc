# V8.9 • four-lug PLA coupling

[Assembly](Marc-V8.9.blend) · [Unsliced plate 00E](00E-dogs-PLA.3mf) · [Fit worksheet](Fit.csv) · [Torque cases](Torque.csv)

![Lug side](Dogs.png)
![Socket side](Sockets.png)

Use the V8.7 cradle with the V8.8 clamp frame. Replace the disc and hub together. Each rounded lug surrounds a drive screw and engages 4 mm into a 4.2 mm deep socket. The existing bolt paths and 10 mm assembled stack remain. No new metal. The lug faces can transfer torque between printed halves once they contact. The horn and rail still depend on the original fastener interfaces. Clearance, preload and friction determine whether the screws or lugs take load first.

## Print and compare

1. After calibration, import 00E in mm at 100%. The six separate STL files duplicate the plate. Both 13 and 14 mm pitch circles remain trial patterns pending measurement of the supplied horn. Keep the servo order on hold.
2. Start with dry PLA, 0.4 mm nozzle, 0.16 mm layers, 0.20 mm first layer, five walls and solid fill. Print lugs and sockets up. Inspect preview for missing walls around holes, first-layer flare and sag over underside counterbores. Use the filament maker's profile. Label by object name before removing the parts.
3. Try Disc-14 with Hub-14-10 first. Suffix 10 means 0.10 mm nominal side clearance. Try 16 (0.16 mm) if tight. Use the corresponding 13 parts for P13. Check full face seating without forcing, free hand separation and 10 mm total thickness. Inspect layer lines at each lug base. No tapping or powered test.
4. Use removable marker on the flat flanks. Twist gently both ways while seated, then inspect transfer on all four sockets. Record free rotation and uneven contact. The ideal centered geometry reaches first contact at 0.71° or 1.14° in one direction. Full reversal play could approach twice that before fastener effects. Reject binding, rocking, cracking or single-lug contact.

## What the torque numbers mean

The [C018 specification, page 3](https://akizukidenshi.com/goodsaffix/STS3215-C018.pdf#page=3) lists 10 kgf·cm rated and 30 kgf·cm stall, approximately 0.98 and 2.94 N·m. Stall is a comparison case only. No movement-specific torque trace or printed strength measurement is assumed.

Torque.csv divides applied torque by engaged lug count and 6.55 mm radius. Average bearing pressure uses the 3.1 × 4 mm flat flank. Root shear uses the rounded section minus the screw hole. At rated torque the four-contact estimate is 3.02 MPa bearing and 2.38 MPa shear. With one contact these rise to 12.07 and 9.52 MPa. These averages omit root bending, local edge pressure, layer adhesion, backlash impacts, heat, fatigue, socket breakout and fastener failure. No safety factor or capacity claim follows.

## Validation before motion

Use a guarded, unpowered fixture and a sacrificial pair. Support the parts coaxially and drive the two halves independently without a bolt bridging the interface. Keep fingers clear. With a calibrated torque tool, start at 0.05 N·m and unload after each step. Check 0.10, 0.25 and 0.50 N·m in both directions only while seating and contact stay even. Record torque, angle, residual play and damage. Stop on whitening, splitting, slip or permanent movement. Do not use the gearbox as a brake. These screening steps cannot qualify rated operation. A separate full joint test with verified fasteners and repeated reversals at measured movement loads is required.

## Reproduction

Run V8.7 extract.py first, then build.py here using the V8.7 CAD environment with V8.4 on PYTHONPATH. Run scene.py with the V8.7 Blender file open. The saved assembly shows P14-10. The inherited 157,959 nominal pair checks include bounding-box rejections, both tight patterns, ±8° sampled pitch, P14 service motion and driver checks. All four fits separately passed sampled axial insertion without overlapping volume. Loose sockets remove more material. Only geometry was checked.
