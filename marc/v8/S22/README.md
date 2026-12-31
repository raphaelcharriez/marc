# Marc V8.4 • Galaxy S22 head study

[Download S22 office kit](../../../office/archive/Marc-S22-Office.zip) · [Five-page worksheet](../../../office/S22/Bench.pdf) · [Work laptop prompts](../../../office/S22/Prompts.md)

[Open the Blender assembly](Marc-S22.blend) · [Three supplemental plates](plates/) · [Print dimensions](Print.csv) · [Clearance results](checks.csv)

![Assembled S22 head](Marc.png)

**Fit prototype for a bare base SM-S901.** The shell silhouette, ears, neck interface and eye art are unchanged. The black camera opening and the USB service slot are visible. Blender frames 1, 61 and 121 retain the assembled, exploded and service poses. The USB gauge is hidden by default. The three rear lenses illustrate placement only. The enclosed rear cameras have mechanical clearance but cannot see through the back.

## What to measure first

Samsung lists [146 × 70.6 × 7.6 mm](https://www.samsung.com/de/support/mobile-devices/vergleich-galaxy-s23-galaxy-s22/) and shows the [control and camera layout](https://image-us.samsung.com/SamsungUS/samsungbusiness/pdfs/datasheet/Galaxy_S22_Unlocked_Spec_Sheet.pdf). The following values are design assumptions, not a Samsung tolerance drawing. Measure without a case. Include any protector in the thickness check. All dimensions are millimetres.

| Feature | CAD allowance | Check before using a phone |
|---|---|---|
| Rear island | 47 along phone × 25 across, up to 4 proud. Relief leaves 0.75 behind this envelope | Measure from earpiece end and button edge, including lens rings. No pad or bridge contact on the island. |
| Buttons | 58 long starting 22 from earpiece end, 1 proud | Keys face up. Confirm free travel during insertion and removal. |
| Display | Central 132 × 60 rectangular sightline. Eyes centered on the phone. | Display an alignment grid at landscape orientation. Check all four edges and disable unwanted rotation. Full panel visibility is not claimed. |
| Selfie lens | Center 5 from earpiece end on midline. Tested 40° half-angle from a 2.25 radius. | Compare an unobstructed camera preview with the installed view against a plain wall. Check all corners for shading. |
| USB-C | Centered straight plug body 8 thick × 13 wide through a 9.5 × 15 side cut | Measure overmold and port offset. Confirm full engagement with no sideways force. The orange gauge represents the overmold only. |
| Retention | Two bridges on existing bosses. 1.05 rear pad gap and about 0.45 at front lands | Measure actual gaps before selecting soft pads. Never use screws to force the fit. |

![Raised bridge over camera housing and plug clearance](Retention.png)

## Bench order

1. Keep [Plate 00](../../../office/) first. Preserve the original V8.4 pack and electronics blanks. Skip its S23 phone blank. **03S** replaces that blank only. Its overall 146 × 71.6 × 11.6 includes simulated keys and camera housing. Print flat face down. Mark the end opposite the camera island as USB.
2. Compare the gauge with real device measurements before printing **13S** and **14S** instead of 13 and 14. Keep 15 and 16 on hold until the fit is verified. Use the actual PETG profile in Studio. Start with 0.16 layers, four walls and a brim on the narrow raised bridge. Preview the USB roof, camera flare, side-printed screw holes and curved lip for local support. These are unsliced meshes. Use the 3MFs or the equivalent STL files once. The parts directory contains assembly coordinates and reference solids only.
3. Rest the bezel face down on a clean soft surface. Dry-seat the black mask with its flare on the camera side. Apply removable tape away from the opening. Place thin soft pads on the perimeter lands. Fit the dummy face toward the mask, keys up, USB toward the slot. With the back facing you, the island is on the right.
4. Place the raised Bridge1 over the island and the flat Bridge-1 on the USB side. Teal pads in Blender show four fitted 4 × 8 contact areas. Use four existing M2 × 6 low pan screws. Check the bosses bottom against the bridges without clamping the dummy. Stop for bowing, drag, rocking, a pressed key or a blocked plug. Remove the bridges and lift the dummy straight out.
5. Record the observed dimensions and any interference before trying an unpowered handset fit. Keep the original structural and power holds. No charger, powered chassis or motion test is approved by this fit study.

![USB overmold gauge and black camera flare](Access.png)

## Verification and reproduction

Run python fit.py here with NumPy and manifold3d, then open ../V8.4/Marc-V8.4.blend in Blender 5.2 and execute scene.py from this directory with Blender's -P option. The scripts regenerate this study in place. Keep the original model intact.

The intersection report checks nominal solids at neutral, including the schematic wires, four pads, optics and an insertion sample every 1 mm over the final 20 mm with bridges removed. The script also checks the five exported print meshes against their STL equivalents. Zero intersection does not determine tolerance, optical image quality, screw pullout, pad force, cable strain or thermal behavior. No physical measurements have been recorded.
