# Marc V8.6 • single rocker fit review

[**V8.7 removable cradle and split adapter**](../V8.7/README.md) · Optional 00C dry fit after Plate 00. Original tub retained. Check floor grip, horn measurements and 6 mm inward slide with a dummy. P13 and P14 are trial patterns. Keep C018 and powered assembly on hold.

**Hold the servo order for seller confirmation.** The [Amazon Stemedu variant](https://www.amazon.com/dp/B0FKY4Z15R) lists a POM horn and 25T Ø5.9 spline. The [FEETECH C018 drawing, pp. 4 and 6](https://akizukidenshi.com/goodsaffix/STS3215-C018.pdf#page=6) specifies the shaft and M3 × 6 center screw. Neither establishes the supplied disc pattern or a usable threaded case mount. No power or load approval.

[Blender assembly](Marc-V8.6.blend) · [Two pattern gauges](00R-patterns-PETG.3mf) · [Pair tests](Checks.csv)

![Keyed crossmember and four orange clamp bolts](Coupling.png)

## What changed

The saved V8.5 scene and V8.4 fallback use a 137 × 6 × 10 hollow tie with obsolete guards. The published 04 print is the 136 × 31 × 18 keyed beam. V8.6 restores the beam and matching 08 guards directly from the print STLs and adds four M3 × 25 and captive nut proxies. **Use the published STLs. Regenerating from the incomplete legacy V8.2 revised directory can revert the beam.** S22, battery and exterior panels retain their placements.

The tub carries the servo case. The output horn drives the right rail through a 1 mm backer and bearing-supported boss. The keyed beam locks the two rails together so the left passive pivot follows. No direct spline-to-beam bracket is needed. The beam center is 69.8 mm forward of the shaft along X. Clamp axes are 16 mm apart per side at Y ±62.2. The original 10 mm key and 10.34 mm pocket allow 0.17 mm per flank before print variation. Test the existing 01 seat and 02 key before committing to 04.

![Target horn, backer, boss and four outboard screws, exploded](Horn.png)

## Seller message to copy

> For ASIN B0FKY4Z15R, can you send photos of the actual ST-3215-C018 label, both faces of the supplied horn and the output side of the case, with a dimensioned drawing? Please confirm the horn OD, mounted height from the flat case face, center screw head diameter and protrusion, four-hole spacing across opposite holes, thread type and usable depth. Which case holes are approved for mounting? Please provide their positions relative to the shaft, the supplied screw type, allowable engagement and any required bracket.

| Interface | Marc target in mm | Decision |
|---|---|---|
| Case | 45.23 × 24.73, 32 deep envelope, shaft offset 12.5 | Nominal box clears surroundings. Shaft section centered by assumption. |
| Mounting ears | Two centers 29 from shaft toward motor end, ±10.25 transverse, Ø2.4 tub holes | No conventional external ears established. FEETECH calls out PA2.0 self-tappers. Do not remove housing screws or install the modeled M2 × 5 without approved mounting details. |
| Horn | Ø19.2, four points at 90° on Ø14 circle, 9.90 adjacent | Pattern is Marc's requirement. Plastic pilot holes require a suitable fastener design. |
| Axial stack | Flat case datum Y55.5, seated horn outer face Y58.5, backer ends Y59.5 | Measure installed height of 3.0, including any hub offset. A thicker stack may preload the bearing. |
| Center | Ø6.5 minimum nominal rail passage, Ø6 head trial, Ø6.4 tool trial | Check actual head and tool on cooled prints. The center screw and spline teeth are omitted from the render. |
| Four horn screws | M2 × 14 proxy from Y70.4 to Y56.4 | Only 2.1 theoretical penetration into the horn. Verify usable thread, bottoming and pullout before loading. |

If any target differs, revise the backer, boss or cradle to measured parts. Avoid enlarging the bearing support or substituting screws on speculation. If the supplier cannot document the interface, one returnable measurement sample is the remaining option before final CAD.

## Bench sequence

1. After Plate 00 calibration, open 00R at 100% in millimeters as two separate objects. Use dry PETG, flat faces down, 0.4 nozzle, 0.16 layers, 0.20 first layer, four walls and no supports. Preview holes, then measure after cooling. The two top-level STLs are alternatives. Do not print the geometry directory.
2. Check the 43 × 27 template against the unpowered case. Sight the shaft concentrically through the oversized Ø10 window, align the long edge parallel to the case and check both holes. Verify offsets independently with calipers. Compare the Ø19.2 disc template to the supplied horn using loose pins without forcing. Opposite equal holes measure outside span minus one hole diameter. These are visual gauges only.
3. Record installed horn height, head size, thread type and depth. Stop if any are unknown. Keep plates 04, 05 and both 08 on hold until fit and power review.
4. For a subsequent supported dry assembly, mount the verified case and center-fastened horn first. Fit the backer and boss, then the right rail. Start all four horn screws **before the right outer rail and cover**. Install the passive side and capture the beam nuts. Start all four beam screws before tightening diagonally **before fitting the head**.
5. With the actuator decoupled, check free motion ±8° by hand, bearing drag, equal rail spacing, cable clearance and clamp witness marks. Never force the gearbox. No powered test yet.

## Reproduction and limits

Run extract.py in background Blender, then fit.py here with V8.4 on PYTHONPATH plus NumPy and manifold3d. Run scene.py in Blender with ../V8.5/Marc-V8.5.blend open. The script reloads the saved result and checks inherited vertex positions and replacement bounds at frame 1.

42,967 sampled pair checks including bounding-box rejections showed no overlap above 0.001 mm³ for the tested proxies. Relative pitch uses 1° increments. Another 2,024 neutral driver checks found 11 blocked pairs with the full assembly in place. Two Ø5 beam driver paths hit the phone and bezel. The Ø3.8 horn driver paths hit the cover and three also clip the outer rail. The assembly order above clears those modeled obstructions. No insertion simulation, real connector sweep, stiffness, strength, tolerance stack, gear indexing or thread validation. The case proxy excludes intended mating parts. These renders are selective views of the proposed joint.
