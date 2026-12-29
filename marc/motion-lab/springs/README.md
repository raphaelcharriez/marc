# Marc • Passive rocker suspension

[Full-speed film](Marc-springs.mp4) · [Half-speed comparison](Giggle.gif) · [Replay data](tests.csv) · [Sensitivity](sensitivity.csv)

The existing drives and rocker servos supply energy. Each rocker pivot gains a passive vertical slide along the chassis Z axis with ±4 mm nominal travel. Two identical linear springs support 780.9 g of sprung mass at neutral ride height. Each is preloaded to 3.83 N. The 0.45 N/mm option requires about 8.5 mm of preload compression plus space for working travel. The model assumes ideal guides and leaves the shell and wheelbase unchanged.

## Film

* 0.0 s — Twist, archive 72. A 101° heading span with 11° pitch span.
* 3.2 s — Kick, archive 99. Peak wheel gap 12.7 mm and 4.1 mm peak-to-peak change in left versus right slide displacement.
* 6.4 and 9.6 s — Giggle. Identical feedback policy, first rigid then sprung. Chassis height is measured at the midpoint of the nominal pivot line, excluding the slides. Peak-to-peak height rises from 0.23 to 6.63 mm. End drift rises from 8.8 to 17.6 mm. Peak modeled rocker torque rises from 0.244 to 0.283 Nm.

## What produced the bounce

972 novelty trials explored three rates (450, 850, 1500 N/m) crossed with three damping coefficients (2, 6, 12 N·s/m per side). Design IDs 0–8 run through damping first. ID −1 is rigid. Of 598 passing trials, 144 were archived. All were replayed on all ten setups. 123 passed on both their discovery setup and rigid across nominal and two perturbed cases. Ordinary moves gave little common vertical travel. See spring_stats.py for medians.

A separate targeted evolutionary search tried 320 rhythmic policies on both soft springs and rigid. It rewarded shared suspension travel and extra body bounce. The selected 3.86 Hz policy passed nominal and two perturbed cases with spring displacement below 3.6 mm from neutral. The cases use rear grip, voltage and delay of (0.25, 5 V, 20 ms), (0.2125, 4.75 V, 40 ms) and (0.2875, 5.05 V, 0 ms). These are selection conditions. Nominal stroke reaches 3.43 mm, leaving 0.57 mm. Estimated minimum floor clearance falls from 7.29 to 4.19 mm. Values are sampled every 20 ms and may miss peaks.

At 0.45 N/mm the height swing at 3.86 Hz falls from 6.63 to 4.23 to 2.82 mm as damping increases. At 4.6 Hz the lightest damping produces 4.13 mm of travel past neutral, beyond the nominal stop. MuJoCo limits are compliant. Exclude that case.

## Prototype decision

Test a guided bench carriage with interchangeable springs and a lockout before changing the chassis. Compare 2 and 6 N·s/m equivalent damping. Measure loaded sag, ring-down, side play and binding. Check the full swept volume of the encoder, harness and cassette. The servo must move with its pivot or use a coupling that accommodates translation. The current model retains servo mass on the body and has no moving carriage mass, guide friction, real speed limits or internal collision checks. The Blender shell illustrates motion only. Floor estimates use the stock CAD pitch sweep corrected for pivot height and approximate roll. These experiments do not qualify hardware commands.

Run springs.py, spring_check.py, spring_stats.py, spring_bounce.py, spring_film.py and spring_sensitivity.py from marc/motion-lab using ../../lab/.venv/bin/python. Render ../v4/mechanical/Marc-4.1.blend using springs/render.py at 25 fps.
