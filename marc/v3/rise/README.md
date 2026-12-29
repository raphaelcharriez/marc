# Marc V3.1 · Rise, balance and return

[Play 98-frame simulation](Marc-rise.mp4) · [Blender replay](Marc-rise.blend) · [Original trajectory](motion.csv) · [MuJoCo model](candidate.xml)

**Recommendation** — Prototype the 93 mm geometry as a separate, restrained test rig. Keep V3 as the baseline. V3.1 trades four-wheel braking margin for the ability to balance. It keeps conventional smooth wheels and the same electronic parts, and changes the stance visibly. No parts were purchased. The V3 budget has not been re-quoted.

![Standing](Up.png)

## Changes in millimetres

| Dimension | V3 | V3.1 |
|---|---:|---:|
| Front axle ahead of pivot | 46 | 28 |
| Pivot behind original body datum | 0 | 21 |
| Rear axle behind pivot | 65 | 65 |
| Wheelbase | 111 | 93 |
| Front axle ahead of original datum | 46 | 7 |
| Rear axle behind original datum | 65 | 86 |
| Track and diameter | 168 / 68 | 168 / 68 |
| Calculated body lean at 30° bar angle | 29.67° | 3.55° |
| Static front load fraction, body level | 68.9% | 92.5% |

The front wheels moved 39 mm rearward relative to the shell. The motor and encoder move with each bar. The sliding effect in the replay comes from rolling the wheels, not a linear actuator. The layout shortens the side covers, moves the two lift servos, changes the shoulder and motor pockets, and lengthens the rear housing for clearance. The S23 and 15 mm neck offset from V3 remain. A 28 mm lever leaves much less space for shafts and pivots. No fabrication-ready bearing, wiring or mounting stack is implied.

## How it works

Start with all four tyres on the ground. The bars move slightly negative to tip the body forward. Both drive wheels roll back to catch the centre of mass as the bars rotate up. Then the drive controller makes small corrections. The bars lower while wheel torque shifts the load back onto the rear axle. The controller switches to damping on touchdown. There is no support force in the baseline trial.

The wheel feedback uses a linear quadratic regulator around the calculated two-wheel equilibrium. The state includes encoder-based travel, pitch, bar angle and rates. ctrl.py estimates a local linear model with 8 ms steps and solves the discrete Riccati iteration. cycle.py uses the first gain row at 250 Hz plus a scheduled lift position command. The second gain row is not sent to the servos. Torque is limited by a simplified 6 V DC motor line and current-equivalent cap. These are simulation units, not firmware or PWM values. Rear height in the landing logic is simulator feedback. A real controller needs an estimator or contact sensor. This is classical feedback control, with no trained neural policy.

## Test results

- [Geometry sweep](sweep.csv) — 22 of 54 geometries passed one nominal cycle each. The starting V3 geometry failed this particular controller and schedule. [Timing exploration](training.csv) uses overlapping development seeds.
- [Nominal candidate](motion.csv) — 50.53 mm minimum rear clearance during the scoring window, 44.55 mm maximum front axle displacement from start, 73.85 rpm peak drive shaft speed, 0.215 N·m peak lift torque per side. Estimated rear approach speed 0.181 m/s. The animation shows this case. It is a 25 fps sampling of the free-body and bar poses. The plain, axisymmetric tyre surfaces do not track tread rotation.
- [Geometry check](clearance.csv) — Blender tested both rear wheel envelopes against the head over whole degrees from −7° through 32° and yaw 0° through 25°, mirrored by symmetry. The moving drive envelopes were checked against the tub, shoulder and selected fixed component meshes. No sampled triangle crossings in 1,040 angle pairs. The nominal tub has 4.58 mm minimum floor clearance using pitch and height. Edge tolerances, internal containment, wiring, other pairs and complete contact geometry remain untested.
- [Development stress runs](stress.csv) — 100/120 passes. Front friction 0.45–0.85, rear 0.16–0.35, body mass ±5%, body mass-centre shift ±3 mm, wheel torque limit 0.038–0.060 N·m, observation delay 0–8 ms, fore/aft force for 60 ms up to 0.45 N. These are screening ranges, not measured distributions.
- [New paired runs](paired.csv) — 82/100 passed without calibration and 91/100 with it. Same random case per pair. The calibration estimates the horizontal gap from centre of mass to front axle with ±0.5 mm assumed error, then adjusts the pitch target using a 44 mm reference height. All nine calibrated failures exceeded the fixed nominal pitch-error allowance. Those nine did not record belly contact. This score measures pose as well as stability. Do not read it as real-world reliability.
- [Braking](road.csv) — On the model with rear friction 0.25, a 0.20 m/s approach and a commanded 0.5 m/s² deceleration stopped in 46.7 mm after the command. At 1.5 m/s², the rear lifted 2.35 mm. A very abrupt 10 m/s² request lifted it 9.22 mm. The [alternative posture](posture.csv) added 0.09 rad to the bar command while driving and reduced those lifts to 0.07 and 2.62 mm. Use gradual stops during initial testing. A physical emergency stop still needs independent validation.
- The 0.8 rad/s pivot target reached 0.799 rad/s in the model at rear friction 0.25. Ground steering, braking and active balancing are separate experiments.

Pass requires the full cycle, only wheel contacts with the floor, both fronts within 1 mm of the floor, rear clearance over 38 mm during 1.45–1.99 s, pitch error below 3° then, travel under 100 mm, wheel speed below 100 rpm, lift speed below 255°/s, rear wheels within 0.5 mm at finish, low final speed and pitch. Checks are sampled at 4 ms. See evaluate.py for exact predicates. MuJoCo uses 2 ms steps, simplified inertia and floor contacts, no self-collision or motor heat, and a fixed head. The collision box for the belly is approximate. No loose cables, gearbox backlash, tyre compliance, rough terrain or battery sag are simulated.

## First physical check

Print [Axle-93.stl](Axle-93.stl) in millimetres on the H3C. The 115 × 20 × 4 mm gauge prints flat without supports. The short end goes forward. Check the two end holes (3.3 mm) and the pivot datum (6.4 mm) at 28 and 65 mm from their respective ends' axle centres. This is a layout tool only. Do not mount loaded hardware on it.

Use a tethered, unpowered mock-up with dummy phone mass and bars locked level. Measure both axle loads on equal-height scales. Compute front-axle gap in mm as 93 × rear load / total load. Nominal is 6.98 mm, about 84 g on the rear of a 1.125 kg model. If far off, update the mass model first. Validate sensor timing, gradual stops, a positive rear contact signal, servo travel and power loss on a catch rig before unrestricted testing. Avoid testing with the real phone installed.

## Reproduce

Keep the archive's directory structure. From marc/v3/rise run trials.py, tune.py, calibration.py, road.py, posture.py and gauge93.py using Python with MuJoCo 4.2 and NumPy. Run Blender 5.2 in background mode with -P replay.py. For a preview use Blender -b Marc-rise.blend -P movie.py, then ffmpeg -framerate 25 -i frames/%04d.png -c:v libx264 -pix_fmt yuv420p -movflags +faststart -crf 16 Marc-rise.mp4. Generated outputs are overwritten.
