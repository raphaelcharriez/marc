# Marc V4 · Four-wheel expression study

Marc stays on four wheels. Standing and balancing are outside the requirements. Keep the phone face, expressive ears, smooth conventional wheels and articulated bars. Prioritize readable movement, predictable stops and quiet operation. A giggle should work even with audio muted.

## First motion

Open Giggle.mp4 or the editable Giggle.blend. A small backward anticipation leads into three diminishing nods at 0.65, 0.96 and 1.25 seconds. The eyes narrow and ears warm on each beat. A slower head turn spans the phrase. Both bars move together relative to the body. On level ground this rotates the body about the pivots without a true vertical bounce. Opposing bar commands could unload a wheel. Avoid them for now.

The movie uses the V3.7 appearance and baseline simulated pitch. Yaw, ear color and eye shape are art-directed. The small simulated translation is omitted and bar geometry is held level. Interior parts and cables are not rigged for engineering inspection. No audio or firmware.

## What to prototype

Run test.py from this directory using the existing lab Python environment. screen.csv covers 51 combinations from the V3.1 MuJoCo model. Offset is the rearward shift of the bar pivot and servo proxies relative to the old body reference. Front arm measures pivot to powered axle. The rear arm stays at 65 mm. After settling and trimming both bar servos, the model samples a two-second gesture every 2 ms, with no wheel drive. Contact counts require a floor contact for each wheel body. preview.csv is the 28 mm arm, 21 mm offset baseline. No self-collision, head yaw dynamics, real backlash, wire forces or measured mass distribution. These are comparisons, not actuator commands.

Try a supported adjustable fixture with the 36 mm front arm and zero offset first. Compared with baseline this puts the pivot 21 mm farther forward relative to the body and lengthens the front arm by 8 mm. Check cowl and motor clearance before changing CAD. Use an inert phone dummy. Measure axle loads, braking and turn resistance on the same surface before choosing a stance. Try the 46 mm arm with 10 mm offset if packaging rules out the first option. Reject any gesture causing wheel lift, slipping, visible jitter or unintended rolling. Repeat with actual measured masses. No V3 hardware changes or purchases made.
