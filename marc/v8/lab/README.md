# Marc V8 motion trials

Open Marc-Moves.html locally with WebGL2, or play Marc-Moves.mp4. The video shows three seconds per trial at normal speed on the training surface. Choose the side view at half speed in the player to see pitch. Results are simulation only.

## Protocol
MuJoCo 4.2.0, 4 ms steps. Each configuration ran three seeded searches per task. An episodic Gaussian policy over sinusoid weights was updated by a normalized likelihood-ratio gradient with antithetic samples. Each of 17 updates evaluates 16 sampled policies and the current mean. The final experiment used 7,803 episodes including mean evaluations, excluding validation. The policy is a time-dependent open-loop motor primitive, with local simulated actuator feedback. This is not a perception or balance controller.

The reward favors spectral amplitude at 2.65 Hz for giggle, 0.67 Hz for fake-out and 1.15 Hz for twist. The tasks emphasize pitch, fore-aft travel and opposing neck/chassis yaw respectively. Offset, excessive travel, roll, estimated wheel lift, drive current and actuator effort incur costs. See learn.py for exact weights. Frequency, action family and goals were provided. Phase, harmonic mixture and motor coordination were learned. No hand-authored pose sequence. Dual pitch uses a shared command and a smaller differential term. This biases it toward four-wheel contact and does not explore large independent lifts.

## Mean return across three seeded winners
Compare within each row. Higher is better.

| Rear friction | Task | Rigid | Single | Dual |
|---|---|---:|---:|---:|
| 0.25 | Giggle | 1.58 | 5.00 | 4.63 |
| 0.25 | Fake-out | 4.75 | 5.37 | 5.41 |
| 0.25 | Twist | 6.05 | 8.46 | 7.75 |
| 0.50 | Giggle | 1.40 | 5.02 | 4.69 |
| 0.50 | Fake-out | 3.80 | 4.00 | 3.42 |
| 0.50 | Twist | 5.05 | 6.32 | 5.95 |

The replay picks the highest training return across seeds per design and task. The higher-friction replay uses those same winners without retraining. Results.csv contains all 54 evaluations. Seed count is small and the surface change is only one friction parameter. No claim of statistical superiority.

## Limits and next fixture
Masses are allocations of 992, 1142 and 1198 g. The single design subtracts one servo with zero extra linkage weight. The ideal joint has no backlash or compliance. No shell contacts, wire drag, servo torque-speed curve, power bus, tire deformation or heat. Sphere contacts approximate wheels. Gap is a small-angle proxy. Current is a torque-based approximation with a simulated 0.065 N m drive limit. Return error tracks the pivot in plan, not final orientation. Three-second results do not prove endurance or stability. The illustrations follow recorded transforms but are not CAD.

Prototype a common pivot, measure loaded pitch tracking and current at small angles with ballast, and measure breakaway scrub before revising geometry. Check full swept clearance, mechanical stops and supply protection. No hardware commands are supplied.

## Reproduce
Run from this folder with Python, NumPy and mujoco==4.2.0. Run python3 learn.py then python3 evaluate.py. The 9 NPZ files hold winners and mean-policy reward histories. XML models use the training surface. The HTML is self-contained. To repackage after changing clips, set root in make.py to the local three package directory and run python3 make.py. The embedded library carries its license in the player.
