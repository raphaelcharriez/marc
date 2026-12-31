# V8.4 • rocker sourcing and fit decision

[**V8.7 removable cradle and split adapter**](../marc/v8/V8.7/README.md) · Optional 00C dry fit after Plate 00. Original tub retained. Check floor grip, horn measurements and 6 mm inward slide with a dummy. P13 and P14 are trial patterns. Keep C018 and powered assembly on hold.

[**V8.6 rocker review and seller questions**](../marc/v8/V8.6/README.md) · Hold C018 pending mounted horn dimensions, threads and approved case attachment. The saved V8.5 hollow bar differs from Plate 04. V8.6 restores the keyed print geometry and four clamps. Check 00R patterns and 01/02 seat before structural prints. Fit checks only.

[One-pack C018](https://www.amazon.com/dp/B0FKY4Z15R) · [Waveshare serial adapter](https://www.amazon.com/dp/B0CJ6TP3TP) · [Order and alternatives](First-order.md)

Amazon US displayed Prime shipping offers for both. Prices and availability can change. No purchase or physical verification has occurred.

| Item | Evidence | Decision |
|---|---|---|
| Stemedu B0FKY4Z15R, $27.99 | Selected variant names ST-3215-C018, 12 V, 1:345, with cable and horn kit. The seller branding does not independently authenticate FEETECH manufacture. | Candidate for a measurement sample. No drop-in approval. |
| Waveshare B0CJ6TP3TP, $12.99 | Sold by Waveshare as WSH-SBS-01 for ST/SC servos. Listing photo matches the Adapter A layout. Confirm silkscreen and revision on receipt. | External bench option only. Exclude from the internal build. |

## CAD audit

The [FEETECH drawing, pages 4 and 6](https://akizukidenshi.com/goodsaffix/STS3215-C018.pdf#page=6) gives 45.23 × 24.73 mm versus 45.22 × 24.72 in the simplified gauge. Its shaft is offset 12.5 mm from center, matching Marc. Small nominal differences do not establish manufacturing clearance. The 32 mm case dimension is distinct from the 35 mm dimension and the 36.5 mm tip-to-tip span. Marc’s 37.25 mm gauge includes a mock horn and tail. Subtracting these numbers would give a misleading clearance.

The [neutral mesh test](../marc/v8/V8.4/rocker_fit.py) places the 29 mm local shaft section symmetrically within the modeled 32 mm section as an assumption. The Ø5.9 mm spline and Ø6 mm opposite boss extend 3.4 and 4.1 mm respectively. The rear boss reaches Y 20.90 versus 21.25 on the dummy, 0.35 mm farther inward. Neither cylinder intersects the checked static surroundings. The modeled cable intentionally terminates inside the bus plug. The test excludes mating sockets, spline engagement, real horn seating, manufacturing tolerances, connector bends and motion. The old pitch sweep used simplified proxies.

**Adapter failure.** [Waveshare](https://www.waveshare.com/product/modules/bus-servo-adapter-a.htm) specifies a 42 × 33 mm board. The CAD reserve is 19 × 39 × 27 mm XYZ centered at (86, 18, −0.5). A rectangular 1.6 mm thick trial board intersects the tub in six of six centered axis-aligned orientations. The least overlap is 48.09 mm³. Thickness is assumed. This rejects the existing placement only. Connectors, cables, standoffs, alternate locations and reworked bays require a new study. The Plate 03 adapter block cannot qualify this board.

Run python rocker_fit.py in marc/v8/V8.4 with the CAD NumPy and manifold3d environment to regenerate [all intersections](../marc/v8/V8.4/Rocker-fit.csv).

## Acceptance checks before an internal build

1. Obtain a photo of the actual label and dimensioned horn. Require 25T, Ø5.9 mm spline, M3 × 6 center fastening per drawing, and a horn compatible with the modeled 19.2 mm OD, 3 mm thickness and four M2 points on a 14 mm pitch circle. Confirm flush center screw clearance.
2. Verify the case fasteners. The FEETECH drawing identifies PA2.0 self-tapping screws. Marc assumes two M2 × 5 pan screws on 20.5 mm centers. Check positions and thread engagement. Do not substitute machine screws in self-tapping holes by diameter alone.
3. Measure both shaft ends, plug orientation and cable sweep through ±8° on a supported unpowered fixture. Hold 04, 05 and both 08 plates pending these checks and power review.
4. For a later external adapter trial, verify the [adapter revision, mode and UART levels](https://docs.waveshare.com/Bus_Servo_Adapter_A/Product-Wiring-Example) before connecting the S3. Keep the actuator supply independent of the MCU regulator. No powered release.
