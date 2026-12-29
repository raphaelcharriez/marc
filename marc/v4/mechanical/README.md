# Marc V4.1 · Four-wheel mechanical prototype

![Marc](Marc.png)

The first test is a supported dry fit with inert phone and battery weights. No electronics purchase or live motion is needed. The Blender model shows the mechanical layout and nominal hub and bearing envelopes. It omits flexible leads and the unplaced power system. The body retains its exterior and lift pivots. The wheelbase increases from 93 to 111 mm and the head centre shifts rearward from X −22 to −2 mm. Positive X points toward the rear in CAD.

## Why this stance

[Combined trials](drive.csv) compare five layouts at three rear friction coefficients, two commanded decelerations and three turn rates. Each run ramps up to 0.20 m/s then ramps speed and yaw to zero together after 1.5 seconds. The drive model uses wheel joint IDs, a linear voltage and speed approximation at 5 V, an assumed 0.052 N m torque ceiling and idealized bar position servos. No body self-contact, motor temperature, lash, cable forces or real surface irregularities. The mass proxies predate this revision, including the old head electronics. Treat results as comparative. Reweigh the actual build before tuning.

|Layout at rear friction 0.25|Front share|Static margin|Yaw at 0.65 rad/s request|Peak rear gap during 1.5 m/s² braking|
|---|---:|---:|---:|---:|
|Previous 28 / 21|92.5%|6.98 mm|0.653|2.596 mm|
|36 / 0 benchmark|74.1%|26.20 mm|0.621|0.023 mm|
|46 / 21 with 20 mm head shift|74.6%|28.24 mm|0.615|0.029 mm|

The short benchmark would require relocating the pivot hardware. The selected layout keeps those mounts. At friction 0.4 simulated yaw falls to 0.513 rad/s. Test turn effort on the intended desk surface. The small residual gaps are within the scale of the contact model. The new [giggle replay](giggle.csv) retains all four wheel contacts across 1,001 samples. Only body pitch runs in physics. Eye and yaw animations are separate.

## First prints and assembly

Print only the gauges and one sample of each new interface first. STLs are in mm, at 100% scale. Inspect supports, overhangs and hole sizing in the slicer. The parts have not been sliced or printed. The folder contains changed parts and gauges only. Reuse the V3.2 bridge, tyres, rear wheels and pins, V3.3 chassis and pivots, V3.6 deck and remaining V3.4 head parts. Do not mix old and new wheel plates.

1. **Charging.** Compare the 8 × 12 × 34 mm gauge to your actual USB-C plug body. Print 20_bezel and try the gauge from the end opposite the camera cluster. The opening reaches the phone envelope. Port centre, plug insertion depth and strain relief need checking against the handset. Verify a free fit without loading the port before trying a cable. Charge only while stationary with the motion system off. Check heat and acoustic performance.
2. **Neck.** Test the 37.16 mm pocket and 24.86 mm spindle coupons against a [6805-2RS](https://jsbgreatbearings.com/product/6805-2rs-c3-emq-premium-rubber-seal-ball-bearing-abec-3-25x37x7-6805-2rs-6805rs/). Check for play before printing the cowl, post, collar and stop. Fit 29 to 26, add a 25.2 ID × 28 OD × 0.45 mm shim under the inner race, fit the bearing in 27 and lower onto the spindle. Install 28 with the fork up. The outer lip provides nominal 0.35 mm upward clearance. Verify the stop cannot drag or pull through. Check screw lengths after the thickness change. Check the actual servo horn and test yaw friction before deciding if the SG92R can stay. No gear strength claim.
3. **Head wiring.** Omit the C3, pogo contacts, pads and old shim. J06 is one keyed detachable connector with two flexible pairs through the collar side ports and frame holes. One pair carries supply and return and the other carries PWM and pixel data. Use the Feather S3, retain the level buffer, and reserve GPIO14 and GPIO4 subject to firmware checks. The rear lid has no controller straps. [Flex study](flex.csv) sweeps two 2.5 mm diameter guide paths through ±25° in 1° steps. Each path changes length. Provide a service loop, strain relief and abrasion protection. Check slack at both extremes. The simulation omits actual wire stiffness, connectors, slack storage and fatigue. Do not use the path lengths as cut lengths.
4. **Drive.** Two each of 01, 02, 04, 08 and the transfer blank. Use a [Pololu 1079](https://www.pololu.com/product/1079) 3 mm set-screw hub on each side. It is a proposed metal interface, not a split clamp. Confirm the screw lands fully on the D flat with just 3–4 mm shaft engagement. Fit the hub first, then attach the 3.5 mm transfer disc. The disc deliberately lacks the four inner holes. Transfer the actual hub pattern on a centred jig before drilling clearance for #2-56 screws. Check engagement and bottoming. The four outer holes use a 32 mm pitch circle for M2.5 through bolts. Check nut clearance on the inboard side, bolt heads at the recessed outboard face and tyre runout. Reject slip, shaft thrust or rubbing. Do not run on the printed disc until retention is proven.
5. **Packaging.** The two 26 × 24 × 15 mm fuse and protection placeholders move to (3.5, ±35, 0) mm to clear the encoders. Actual board mounts, connector clearance, motor cable runs, power separation and thermal layout remain for electrical design. The previous harness routing is obsolete.

[Sampled checks](fit.csv) log overlaps above 0.001 mm³ for plug insertion envelope, bearing seats, selected yaw parts and motor/tyre sweep through ±6° at 1° intervals. Only the listed parts in cad.py are checked. [Static pairs](static.csv) record two tiny nominal shaft and bore intersections of 0.0024 mm³ each from the faceted coupling models. Check metal tolerances physically. The hub model omits screw details.

## Cost and reproducibility

[Budget](budget.csv) includes a $55 reserve and excludes the phone, tools and existing bench supply. $386.05 covers the fixture estimate. $456.04 covers the mobile estimate. The extra drive regulator is a provision only. [Harness](harness.csv) is a planning map. No battery release or powered assembly approval.

Run drive.py and gesture_check.py with MuJoCo and NumPy from this folder. Run cad.py with manifold3d and NumPy, costs.py with standard Python and render.py with Blender 5.2. The ZIP includes the relative source dependencies. The saved Blend opens independently.
