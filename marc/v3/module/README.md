# Marc V3.2 · One wheel module

![Exploded view](Exploded.png)

**Print the fit coupon first.** This is an unpowered, hand-turned bench assembly for the 93 mm V3.1 layout. It is not a weight-bearing suspension. Do not install Marc, energize the drive or run the balancing controller with these parts. The servo needs an independent concentric load-bearing pivot and the pin and tread need positive retention before powered testing.

[Closed view](Assembled.png) · [Open view](Open.png) · [Hardware by quantity](hardware.csv) · [Blender](Wheel-module.blend)

## Print order

Use the H3C profile in Bambu Studio, millimetres and 100% scale. The 3MFs contain model geometry and placement only. They do not include printer profiles or G-code. The STLs are alternatives to the same geometry. No build has been physically tested.

1. [First-fit.3mf](print/First-fit.3mf) or [00_fit.stl](print/00_fit.stl). Print flat in the intended rigid material. Suggested starting point is a 0.4 mm nozzle, 0.16 mm layers and four walls. Look down on the 70 × 32 × 6 mm piece with the notch at left. From left to right the top pockets are 13.05, 13.15 and 13.25 mm in diameter and 5 mm deep. Below are D-shaft samples with 0.08, 0.16 and 0.24 mm diametral allowance. Press only on bearing outer races. Do not hammer the gearbox. Choose a slip fit without rocking, binding or force. Record the combination. Default files use the middle pair. If changing them, adjust seat and clear in build.py and regenerate before proceeding. Avoid scaling the whole part.
2. Print 01_inner and 09_servo_template individually first. Test mounting hole centres on actual hardware without applying power. The stationary template is a drilling and clamping aid, not a finished servo cradle. Confirm connector exits. The horn circle diameter is 14 mm. The four body holes are on a 20.7 × 20.5 mm rectangle offset behind the output. These are different patterns.
3. [Rigid.3mf](print/Rigid.3mf) contains all eight rigid pieces for one side, including 01 and 09. Remove duplicates or use individual STLs. PETG is a starting point for dimensional checks. Print 06 in smooth black rigid material and 07, 08 in ivory for the render appearance. Colour assignment is manual. The lid prints outer face down. Inspect the sliced rear bearing pocket roof, bridge blind holes and recessed fastener seats for unsupported edges. The rear seat down-facing ledge may need local removable support. Check dimensions after cleanup. Leave the pin bore round.
4. [Flexible.3mf](print/Flexible.3mf) contains the front tread only. Trial a firm TPU with its material profile. Align the three internal slots with the core ribs. The 5 mm centre strip stands 0.8 mm above each shoulder. The slip-on tyre is for fit assessment. Check that it does not move axially while turning by hand.
5. Make one side before duplicating. The part geometry is symmetric vertically. The opposite assembly can use the same set turned over about the front-to-rear axis. Keep the motor at the short end. Verify both cable routes and actual servo handedness before building a pair.

## Assembly on the bench

Use [hardware.csv](hardware.csv) as an interface checklist. Unverified dimensions are targets, not confirmed catalogue parts. Model X increases from front to rear. Z points outboard. Wheel faces lie at Z 0 and 19 mm. The clear distance between plates is 23 mm. Centres are 0, 28 and 93 mm.

1. **Bridge.** Install two M3 inserts in each end of 03. Its blind pilots are 4.08 mm by 7 mm. Use the chosen insert maker's pilot specification. Test in scrap first. Attach 03 to 01 with the two recessed inner screws from the chassis side. The bolt axes are at X 46.5 and Y ±8. These must be flush. The old full-length bolt arrangement hit the servo.
2. **Motor and lift interfaces.** Place the motor on the chassis side of 01, using the two M1.6 hole centres 9 mm apart and the 4.5 mm boss opening. Screw from the wheel side. Measure available thread depth before selecting lengths. The plate leaves 2.35 mm under the head. The shaft projects only about 3–4 mm into the core after the plate and running gap. Check this directly. Mount the horn behind the pivot holes, fasteners recessed into the wheel side. Confirm the central screw and boss clear the plate. Clamp the servo template separately. Verify a free sweep without using the horn to support the assembly.
3. **Rear wheel.** Fit one 624ZZ in each end of 06 with a 9 mm inner-race tube between them. Seat the second bearing without preloading it. Add 07 on the visible side with thin temporary adhesive behind it. Use one 2 mm inner-race spacer on each side of the hub. Bearings and spacers must turn without shield contact. Pass a smooth 4 mm alignment rod through the stack during dry fitting.
4. **Front wheel.** Press one bearing into the outboard recess of 04. Slide on 05. Engage the D flat gently. Place the 1.75 mm shim against the outer-side bearing's inner race. Support the wheel independently so the motor sees no bending load.
5. **Outer plate.** Place 02 over the bridge, fasten with two M3 × 8 screws, and replace the alignment rod with the shouldered rear axle. Modelled grip is 31 mm including both plates. Use a locking end matched to the chosen axle. Keep threads outside the bearing bores. Insert the 4 × 12 mm front support pin through the plate, shim and bearing. If it binds with the motor engaged, stop and check concentricity. The front shaft and bearing must share an axis.
6. **Cover.** Place the pin pad and temporarily attach 08 on its four underside lands using 0.25 mm removable tape. The smooth cover hides the hardware. The pad and cover are temporary pin capture only. Remove in reverse order. No snap latch or locking fastener is claimed.
7. **Acceptance.** Check for rubbing through a full revolution, wheel runout, D-flat play, axial creep, bolt projection and free rear spin. Verify the 2 mm nominal face gaps, check actual bar sweep from −7° to +32° on a fixture, and weigh each subassembly. Recheck V3.1 mass distribution and braking before any dynamic test.

## Validation and open engineering

The generator checks edge pairing, triangle area and connectedness of printable solids, static intersections, then rotation against the stationary servo case and template in 1° steps. The included CSV reports list intersections only. Empty data rows mean no detected volume over 0.0001 mm³ in the modeled set. Display bevels exist only in Blender. The exploded view spaces groups for readability. It does not show every thread, case screw or cable. Geometry checks do not account for tolerance accumulation, play, bending or axial clamp forces.

The new carrier sits nominally 68.5 mm from the robot centre at the original 168 mm track, only 0.5 mm beyond the 68 mm half-width of the V3 tub. The inboard servo template overlaps the space reserved for the tub wall. Cut a dedicated mounting window and verify the full harness and frame in separate chassis CAD. Do not transplant this bracket into the old solid shell. The revised case envelope and added hardware invalidate any assumption of unchanged mass. The previous $400 ceiling remains, but the custom pins, spacers, structural pivot and exact fastener prices are unresolved.

## Sources and reproducibility

- [Pololu drawing, page 1](https://www.pololu.com/file/0J949/micro-metal-gearmotors-dimensions.pdf#page=1) and [5142 specifications](https://www.pololu.com/product/5142/specs). The outline uses 32.5 mm overall before shaft and a 10 mm shaft allowance. Verify exposed length because the product text also lists 9 mm.
- [Waveshare ST3215 dimensions](https://docs.waveshare.com/ST3215_Servo) and [drawing](https://docs.waveshare.com/assets/images/ST3215_Servo-Size-7d9771d2fa5aba25a01e60994ec44ac1.webp). Envelope 45.22 × 24.72 mm, output axis 10.11 mm from the end. The mock-up omits backside hardware and socket relief. Verify the delivered revision, horn threads and offsets.
- [EZO 624ZZ bearing dimensions](https://www.ezo-brg.co.jp/english/product/spec.php?eid=00391&unit=mm). Nominal 4 × 13 × 5 mm.

Rebuild in Python 3.10 with manifold3d 4.0.0 and NumPy 2.2.6. Run build.py, then plates.py, then Blender 5.2 in background with -P view.py. Scripts overwrite generated outputs. Only files in print are for slicing. The scene folder includes simplified metal hardware for Blender.
