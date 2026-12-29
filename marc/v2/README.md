# Marc V2 · 01 / Galaxy S23 fit study

Keep the V1 face, smooth wheel covers, two drive motors, two lifting bars and Bluetooth architecture. Base Samsung Galaxy S23 only, without a case. [Samsung specification, page 3](https://image-us.samsung.com/SamsungUS/samsungbusiness/mobile/phones/galaxy-s/galaxy-s23/hhp-s23-spec-vzw_apr23.pdf#page=3) gives 146.3 × 70.9 × 7.6 mm and 168 g. Phone and existing Bambu Lab H3C excluded from the $400 robot ceiling. See budget.csv for allowances, not quotations. No parts purchased.

## Blender

Open Marc-V2.blend. Frames 1–3 show the exterior, exploded phone stack and internal space reservations. Rendered PNGs are included. The case and face are styling surfaces. The display graphic floats over the front as a visual proxy. Cut an actual bezel opening in later CAD. Do not print the entire Blender model.

Inside, teal boards stand for logic and sensor space, dark blocks for battery and lift drives, copper for motor space and green for neck servo and cradle. These are provisional envelopes without connectors, driver, converters, harness, fasteners or a proven transmission. The offset from the motor boxes to the wheels needs a transmission study. Do not select parts by matching box colours or sizes. The rear wheels retain the original look while the steering test is open. The smooth covers moved out 2 mm each to clear the hub caps.

## First test print

1. Load S23-fit.stl in Bambu Studio in mm. Expect 151.2 × 75.8 × 8.4 mm, open side up. Use the installed H3C profile. Suggested first trial with a 0.4 mm nozzle, 0.20 mm layers, four walls, PLA for room-temperature fit only, no supports. Check first-layer expansion and remove burrs. This file contains no machine-specific G-code.
2. Place the cradle on a level surface with the long upper and lower edge stops to the right. Use a card template first. Place an uncased, unplugged S23 screen up with the selfie camera at left, USB-C at right. Do not press it into place. Inspect rear camera ring clearance before letting the back rest on the two inner ribs.
3. Designed pocket 147.2 × 71.8 mm, 0.45 mm clearance per side. Measure printed size and play at both ends. Check that no key is pressed, camera rings carry no load, the charging plug reaches and the phone lifts free. The central port opening is 24 mm across. Record actual plug projection, button positions and camera ring footprint. The shell allows at most 14.85 mm at the USB end before wall and curvature. Start with external charging.
4. This is an open desk fixture. It has no positive retention. Never lift the tray with the phone inside or install it in a moving robot. Add padded stops and a bolted retaining bezel after measurement. Recheck thermal behaviour before enclosing a charging phone.

## Checks and next decisions

See fit.txt. Blender tests surface intersections with the solid outer styling mesh. The nearest sampled distances are vertex-to-surface estimates, not guaranteed minimum clearances. They exclude tolerances, the rear cameras, front glass treatment and wall thickness. No physical fit has been verified. The three rear lenses are approximate. The 168 g phone alone adds 25 g over the previous 143 g assumption. Repeat mass and balance studies with the actual cradle and head.

Next build a pinned-down wheel fixture and compare rear omni rollers to ordinary idlers before spending the lift allocation. V1 turning performance was poor. Preserve the interchangeable rear hub and reserve a separate supervised test for lifting. Battery power, rotation stops and charging remain open.

## Rebuild

Run python3 cradle.py for the STL and mesh checks. Use Blender 5.2 in background mode with -P build.py to regenerate the scene, fit.txt and three PNGs. Both scripts use this folder and overwrite generated outputs. Save custom edits separately.
