# Marc | Motion lab 01

This branch leaves V4.1 intact. All measurements below come from CAD or simulation. No parts bought, loaded or printed. The movie uses the original Blender assembly and simulated rigid transforms, with a 50 mm floor grid. The three trials reset separately.

## What moves?

Two powered front wheels give forward motion and differential steering. Two ordinary rear idlers have to slide sideways during a pivot. The two independently powered side bars share the same pitch axis. Together they nod the whole chassis. Opposing them twists the support geometry until a wheel unloads. Head yaw adds an independent glance (held neutral in these tests). No direct sideways translation or independent vertical bounce. Fake a giggle using alternating small pitch pulses and short reversals.

| Film time | Experiment | Observation |
|---|---|---|
| 0–3.2 s | Learned fake-out | 37.8 mm peak excursion along the starting axis, pitch −5.8° to +3.5°, final planar error 4.7 mm |
| 3.2–6.4 s | Pivot | 70.4°/s during the steady window, with center drift |
| 6.4–9.6 s | Opposite 4° commands | 10 mm peak wheel gap, only 1.38° body roll. Simulation only |

The first trial uses episodic reward-based policy search. Ten generations of 14 candidate feedback controllers each run twice with randomized delay and rear grip. Elite candidates update the distribution over ten gains and timing parameters. The reference choreography is hand-authored. The score penalizes tracking errors, drift, effort, wheel separation, pitch extremes and poor return. This learns how to execute a gesture, not which gesture to invent.

Across 36 conditions (six friction settings × three delays of 0–40 ms × two drive voltages of 4.75 and 5.05 V), mean loss fell from 0.734 to 0.486 and mean final position error from 11.6 to 4.3 mm. Requested yaw lobes near +20° and −21° only reached +6.2° and −4.5° nominally. The policy uses simulator state. The inherited mass and contact model lacks full CAD self-collision, cable forces, measured tire behavior and thermal dynamics. Gap estimates use wheel center height minus radius. Zero gap cannot establish load.

Next simulation challenge: discover a quick double take. Reward yaw reversal and return, vary pulse timing, and retain a gallery of different successful trajectories. Separate four-contact runs from intentional wheel lifts. Add measured mass, rolling and sliding friction and CAD joint limits before considering hardware transfer.

## The first two prints

Both STL files reimported as single valid manifold solids. Dimensions are in mm. Print one of each for dry fit using the original material and slicer baseline. Keep the original rails for comparison.

* [14 low profile](print/14_low_profile.stl) measures 102 × 133 × 4.4. Reduced mounting pad height moves the driver and IMU up 1.5 mm. Check screw engagement, solder protrusions and board clearance.
* [15 relief](print/15_relief.stl) measures 102 × 133 × 3. Two rounded encoder cutouts reduce rail volume from 24.97 to 23.16 cm³. Strength remains unverified. Check flex against the stock part under the same fixture load.

With power disconnected, mount the deck, board envelopes, rails, rocker assemblies and actual encoder plugs. Use a dummy phone mass. Center both rockers. Rotate together by hand through small increments toward 8° nose up and 4° nose down, stopping at any binding, cable tension or interference. Record the tightest gap, then repeat with the battery cassette and cable slack secured. These are proposed inspection targets only.

| First interference in 0.25° samples | Nose up | Nose down |
|---|---|---|
| Stock | 12° encoder to rails | 6.5° left encoder to driver |
| Revised | No rail hit through 25° without plugs | 8° encoder to driver |
| Revised with assumed 11 × 12 × 8 plug blocks | 15.5° plug to rail | 8° encoder to driver |

The proposed 3 mm floor margin is already lost at 6.75° nose down on both versions. The cassette reaches the floor near 9.5°. The sweep compares moving parts with fixed envelopes for synchronized pitch only. It does not certify motion limits. Measure real connectors before enlarging the cuts. A shallower cassette is the next useful change for deeper bows.

## Wheel motor screen

Linked manufacturer data are at 6 V. Stall figures are extrapolated limits. The final two columns are simulated at 5 V with rear friction coefficient 0.25 and the same controller. Prices are indicative USD per motor before delivery and tax.

| Pololu | RPM unloaded | Stall kgf·cm / A | USD | Dash m/s | Pivot °/s |
|---|---:|---:|---:|---:|---:|
| [210 MP](https://www.pololu.com/product/5142/specs) |100|1.7 / 0.67|29.95|0.281|70.4|
| [150 MP](https://www.pololu.com/product/5140/specs) |150|1.3 / 0.67|29.95|0.304|64.0|
| [100 MP](https://www.pololu.com/product/5138/specs) |220|0.94 / 0.67|29.95|0.300|54.8|
| [150 HPCB](https://www.pololu.com/product/5192/specs) |220|2.0 / 1.50|32.45|0.305|68.3|

Each motor ran three maneuvers at three grip settings. Rates average seconds 1.30–2.18 at requests of 0.32 m/s and 1.5 rad/s. A linear torque-speed model clips at the lesser of 0.052 Nm or 32% of nominal stall torque. This modeling choice and shared gains can change the ranking. Current draw is unmeasured.

Start with one #5142 pair. Increasing rear friction from 0.15 to 0.40 cut modeled yaw rate from 74.5 to 55.8°/s. Try two conventional rear tire finishes before buying a second pair. Compare #5140 if dash response remains limiting. Keep the $400 robot cap excluding the phone. The previous $456.04 full estimate still needs $56.04 removed.

## Bench sequence

1. Weigh the assembled dummy and measure front and rear axle loads. Keep wheel diameter, ballast, flooring and supply fixed. Mark a 50 mm floor grid and film overhead.
2. With a current-limited supply, accessible cutoff and clear test area, check wheel directions and encoder signs unloaded. Start at low command. Stop on binding, unexpected heating or current limiting.
3. For each rear tire, run five straight starts and five pivots each way. Record voltage under load, current, heading, center drift and temperature in bench.csv. Compare median and worst run. Retune each motor separately before a final choice.
4. Separately fixture one rocker with representative load. Log holding current, backlash on reversal, tracking error and temperature at actual supply voltage. The model peaks near 0.132 Nm during the fake-out and 0.274 Nm during the split. Do not size a servo from these estimates alone. Keep opposing motions in simulation.

## Reproduce from marc/motion-lab

Run python learn.py then python playback.py with NumPy and MuJoCo. Run python refine.py with NumPy and manifold3d to generate all three CAD sweeps and both STLs. The scripts reuse the adjacent V3 and V4 project sources. Render with Blender in background mode using ../v4/mechanical/Marc-4.1.blend and -P movie.py. Encode frames/%04d.png at 25 fps. CSV angles use degrees except meanYawRate in radians/s. Positive pitch is nose down.
