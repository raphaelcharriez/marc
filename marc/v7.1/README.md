# Marc V7.1 • exterior study

Open Marc-V7.1.blend for the full assembly. Open Review.html beside the PNGs for a matching-camera comparison. OriginalV7.png shows V7 CAD under the revised studio lighting. Inside.png is a selective cutaway. The original V7 and P2 print files remain unchanged.

## Changes in mm

* The front rim gains 6 in depth and 4 per side. The screen aperture has softer corners. Recessed acoustic channels lead to the lower edge. The phone, LED shoes and neck stay put. The new diffuser tips rise about 3.6 higher.
* The forward cowl extends 6 farther forward with a rounded lower edge. Internal relief clears the cassette and rails. Rear cable passages remain in the inherited shell.
* Tire shoulders are rounded on the 68 diameter wheels. The front tread is now full width with the internal keys preserved. The rear wheel is still rigid. The new cover adds about 1 per side with a raised arch and an internal recess for the front support screw.
* Neutral envelope approximately 183 long × 214 wide × 201 high. Wheel centers still at −18 and +93 X. Track 168.

## Checks and limits

The final sweep flagged no intersections. poses.csv tests each side at five slide offsets from −2.2 to +2.2 and 13 rocker angles from −8° to +4°. yaw.csv tests the head shells, S23 and ears against both wheel arms and cowl at +2.2 slide, across the same rocker range and 51 yaw angles from −25° to +25°. The yaw test checks exterior clearance only. It does not establish neck stops or servo range. results.log reports changed mesh bounds and any nominal internal or static interference. The filter skips bounding-box overlaps below 0.001 mm and reports intersecting volumes above 0.002 mm³.

These checks use ideal geometry. Check the S23 camera field of view and audio, service access, diffuser fit, body wall thickness, tire retention, side-cover latch and loaded clearances in hardware. The left pod is mirrored. Battery volume, electronics and cable routing remain provisional. No print release or powered test is implied.

In the original workspace run fit.py from motion-lab/suspension/P2 with manifold3d and numpy, then run build.py and compare.py in Blender from v7.1. The scripts depend on adjacent project assets. The Blender file is standalone.
