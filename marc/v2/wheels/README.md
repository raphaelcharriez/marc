# Marc V2 / Steering study

**Build one rear cartridge first.** Keep two independent front motors and two freely rolling rear hubs. Fix the lifting bars down for steering tests. Replace each rear tyre with two staggered rows of free rollers. Rollers rotate about pins tangent to the rim. The main hub handles forward travel while the bottom rollers accommodate lateral motion. A continuous rubber band around the rollers would defeat the design.

## What stays visible

68 mm nominal wheel OD, 19 mm tread envelope, 168 mm track, 111 mm wheelbase, smooth V2 bars and ivory hub faces. Change the black rear tread only where it meets the floor. Small roller seams are visible up close. The front has a 5 mm central running strip with shoulders 0.8 mm below it. Check compression under load, since flattening the tyre widens contact and increases scrub.

## Comparison on a flat floor

Means across seeds 80–85. Same PI and yaw feedback at 250 Hz for every row, nominal bearing drag. Use the magnitude of the positive pivot command. All rows use the same motor torque limits.

| Rear / front | Straight m/s | Arc rad/s | Pivot rad/s |
|---|---:|---:|---:|
| Requested | 0.200 | 0.650 | 0.800 |
| Ordinary / flat | 0.200 | 0.014 | 0.019 |
| Ordinary / centre strip | 0.200 | 0.016 | 0.023 |
| Rollers / flat | 0.200 | 0.578 | 0.703 |
| Rollers / centre strip | 0.200 | 0.637 | 0.779 |

Rear rollers do most of the work. The V1 controller with ordinary tyres achieved just 0.0024 rad/s and with rollers and flat fronts about 0.22 rad/s. The wheel AND feedback changes matter. An ideal spherical front contact also appears in the data as an optimistic bound. A narrow strip is easier to specify and inspect.

Sixfold roller damping gave 0.774 rad/s on the recommended positive pivot. Halving the timestep gave 0.784. These are sensitivity checks. 384 trials cover five geometries, two controllers, four commands and selected sensitivity cases. Trials last two seconds. Reported steady speed is the final 0.8 s average. No new reinforcement learning or additional steering actuator required.

### Separate corner test

For each design, six new seeds × both directions, 3.5 seconds per run. Integrate ideal yaw rate, command angular speed proportional to remaining angle, limit to 0.8 rad/s. Ordinary wheels averaged 3.49° of absolute turn. The proposed design averaged 90.18°, worst absolute error 0.334°, maximum final front axle midpoint displacement 2.16 mm. Marc rotates around the front axle midpoint. Allow the rear to swing through a 111 mm radius at the axle centre plus body width and overhang.

## Mechanical concept, mm

- Front axle is 46 forward of lift pivot. Rear axle is 65 behind. Locate wheels on metal shafts with a bearing-supported carrier and removable cheeks. Keep motor gearing independent of bar lift. Transmission, pin fastening and bearing fits still need engineering.
- Rear drum radius 24. Two rows of 14 rollers each, offset by 12.86°. Row centres ±4.8 across width, pitch radius 29.6. Barrel OD up to 8.8, conceptual length 10.3, pin diameter 1.5. The two rows span 18.4. At nominal dimensions the narrowest roller-to-cheek lateral gap is 0.45 each side. Hub face at 11.8 has 1.2 clearance to the inside of the bar at 13. Allow for runout, print tolerance, axial play and dirt.
- Modelled alloy-coloured pins and supports illustrate placement only. No production bores, retention or bearing interfaces are cut. Verify pin access, adjacent pin ends, barrel end float, seat strength and roller drag with a three-roller sector before fabricating 56 rollers. Do not slice the Blender mesh.
- A custom 28-roller wheel is a parts-count risk. Existing allowance is $20 for the pair. Cost and availability are unverified. Test a commercial passive omni pair on a separate fixture if possible, matching effective wheel radius. Avoid changing Marc's body until it passes. No purchase assumed.

## Physical acceptance proposal

1. Use pinned bars, dummy head mass and a clear test area. Mark the front axle midpoint and heading. Record overhead video, encoder rates, yaw, motor current and any oscillation. Start with a low current limit and check the independent motor cutoff.
2. Compare ordinary vs roller rears on the same chassis. Try the original fronts before changing the tread. Repeat five left and five right turns on hard floor and then low pile. Keep mass and battery condition comparable.
3. Target 90° ±5° in 3.5 s, front midpoint drift under 15 mm and 0.20 ±0.02 m/s straight. Reject binding, motor overload, cap rubbing, skipped rollers or unacceptable vibration. Inspect the compressed front contact width. Test threshold crossings separately.
4. Fit friction, actuator limits, delay and sensor noise to measurements. Tune PI with anti-windup and motor protection on the bench. Simulator torque commands cannot directly drive PWM. Repeat testing with the real phone only after the chassis is stable.

## Files

Marc-wheels.blend frames 1–3 are assembled Marc, isolated module and an open view with the outer bar and near hub covers hidden. bench.py generates the XML variants and runs.csv. corner.py generates corners.csv. Run both using the PIP v8/rl Python environment. render.py uses Blender in background mode. Source dependencies are the V2 build and cradle scripts plus the V1 ground XML in the relative folders.

The model uses 1.27 kg nominal mass, randomized tread friction and motor torque limits from the previous study. Each roller has its own passive joint and three spherical contact samples. Contact is floor-only. The front strip is represented by three coaxial cylinders. The simulation excludes self-collision, carpet, compliance, backlash, lifting, tolerances, stalls, thermal limits and sensor error. The XML is a steering test model. Physical fit and reliability remain unverified.
