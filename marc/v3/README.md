# Marc V3 · Wheel and lift feasibility

![Ground](Ground.png)

**Recommendation** — Test smooth rear tyres and front drive on a locked four-wheel rig. Defer lift purchases. The shell now has space for the nominal moving motors, but the first simulated lift used the belly as a third support. No balancing controller is validated. Nothing was ordered.

[Internal layout](Chassis.png) · [Phone cradle and electronics](Packaging.png) · [Supported pose](Supported.png) · [Parts and prices](parts.csv) · [Bench instructions](BENCH.md)

## Change from V2

| Feature | V3 proposal |
|---|---|
| Face | Same removable Galaxy S23, smooth covers and illuminated ears |
| Neck | Shift head and neck 15 mm forward. The change is reversible in the design study. |
| Lower shell | Increase maximum profile half-width from 62 to 68 mm. Extend nose forward 13 mm and cut two underside motor pockets. These are concept surfaces needing a structural shell and hatch. |
| Drive | 68 × 19 mm wheels on 168 mm track. One motor per front wheel rotates with its bar, keeping the shaft aligned. Free rear wheels have smooth, interchangeable lower-grip tyres. No omni rollers. |
| Lift | Two independent bus servos and a concentric load-bearing pivot on each side. The output spline must not be the only bearing. The bearing stack has not been detailed. |

The Blender timeline has four **independent** studies. Frame 1 is grounded. Frame 2 hides the shell and phone. Frame 3 exposes the chassis. Frame 4 is a 35° mechanically supported pose with the support omitted for visibility. It is not a simulation frame. Do not print the solid styling model.

## Results and limitations

**Clearance.** Blender tested the V2 head exterior against both nominal rear wheel envelopes including hub caps at whole degrees of lift and yaw from 0° to 25° (mirror symmetry). In [the sweep](sweep.csv), first contact with the original head was 39° facing forward, 31° at worst. Moving it 15 mm forward changes these to 53° and 43°. A 35° test limit leaves at least 8° to sampled contact. This is angular separation, not a guaranteed physical gap. A 25 mm offset raised the minimum to 52° but would change the silhouette more.

The [original body](baseline_skin.csv) intersected the lift and drive envelopes. [Widening alone](tub_without_slots.csv) left drive interference. [Final surface tests](skin.csv) and [36 motor sweep samples](drive_check.csv) show zero exterior crossings for the checked component meshes. A part can lie entirely inside or outside without crossing. These checks do not validate wall thickness, panel seams, swept wires, mounts, shaft engagement, head rotation at the neck, or all part pairs. [Spacing](spacing.csv) uses nominal boxes at rest. Zero at motor joins is intentional. CAD dimensions and masses are in layout.py. The motor encoder has an extra provisional 8 × 16 × 16 clearance block. The Blender hub and cap stack still require relief around the shaft.

**Placement.** Estimated total mass 1.125 kg includes the 168 g S23. The 82 g battery sits 9 mm forward of the pivot. Its whole contribution to forward mass offset is only 0.66 mm. Moving the head adds 4.66 mm. The combined centre is about 11.44 mm forward of the pivot, putting about 69% of static weight on the front tyres on level ground. The V2 15 mm mass shift was a sensitivity experiment. V3 uses assigned part masses and nominal centroids, including estimated fasteners, plastics and wiring. Weigh the finished rig before using these results.

**Steering.** [144 MuJoCo trials](steering.csv) across two layouts, four assumed rear friction values, three commands and six matched seeds. The 15 mm offset achieved 0.748 rad/s for a 0.8 pivot target at rear friction 0.25. It reached 0.520 rad/s at 0.40. At 0.25 the forward and arc trials reached 0.200 m/s and 0.627 rad/s against 0.20 and 0.65. The front contact uses V2's 5 mm centre strip. Blender shows a smooth rounded tyre for appearance. PI plus yaw feedback, 0.035–0.06 N·m torque limits, 250 Hz control and floor-only contacts are simulator assumptions. No tyre material or specific motor is validated by these results.

**Lifting.** The [static calculation](balance.csv) gives 25.93 mm behind the front axle for a 35° bar command and an upright body. Static two-wheel equilibrium would require about 26.1° of forward body lean. The moment column is total gravity moment about the front axle divided by two, not actuator torque. The [unassisted simulation](lift.csv) ramps both bar position targets from 0 to 30° in one second. Drive commands are zero. At 1.58 s the rear tyres clear by 15.4 mm, yet the chassis pitches 20.7° backward into floor contact. A lifted rear wheel alone is a misleading success metric. The simulated tub is a simplified box, the arm actuators are ideal position loops with ±0.45 N·m limits, and self-collisions are disabled. Exact impact timing and gap will change. No RL policy is deployed.

**Next test** — Start a supported rig at the calculated equilibrium and verify recovery from small disturbances with wheel feedback. Separately solve the four-to-two-wheel transition. Require zero belly contact, bounded wheel travel, motor current within measured limits and controlled return before allowing free-standing trials. Keep bars locked down in the meantime.

## Budget

[Parts CSV](parts.csv) includes product links and unit prices. $192.72 in catalog references, $149 in allowances and $55 for shipping, tax and iteration totals **$396.72** excluding the S23, H3C and existing tools. The $3.28 remaining is not sufficient to absorb large changes. Inventory, adapters, charger, regulators and protection are unconfirmed. Do not treat this as a purchase order.

## Reproducibility

From the project root run the following with Python, NumPy, MuJoCo and Blender 5.2. The archive includes the required V1 and V2 helper files. Scripts overwrite generated V3 outputs.

~~~sh
cd marc/v3
python3 study.py
python3 gauge.py
../../v8/rl/.venv/bin/python motion.py
/Applications/Blender.app/Contents/MacOS/Blender -b -t 6 --python-exit-code 1 -P build.py
~~~

The Python environment path is local to the workspace. With the archive, use a Python environment containing NumPy and MuJoCo 4.2.0 instead. The baseline and unslotted reports are retained from earlier passes.
