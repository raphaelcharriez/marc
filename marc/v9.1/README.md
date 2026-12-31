# V9.1 • Lift off

[Play six discoveries](https://raphaelcharriez.github.io/marc/marc/v9.1/Lift.html) or download Lift.html and open offline with WebGL2. Try side view at ¼ speed. [All trials retained for replay](Moves.csv) · [CAD overlaps](Sweep.csv)

| Featured move | ID | Lower friction highlight |
|---|---:|---|
| Kick up | 54 | 28.47 mm wheel clearance |
| Giggle fit | 140 | 326° cumulative body pitch |
| Air time | 284 | 408 ms total with at least one wheel above 1 mm |
| Twister | 312 | 305° cumulative yaw |
| Dash | 307 | 646 mm pivot path |
| Soft giggle | 196 scaled | 77.6° cumulative pitch at 6.49° peak joint angle |

## Movement first

All 319 original elites exceed 8° on the search surface. 307 reach the 0.48 N·m controller cap there. Torque at saturation is delivered model effort, not the required uncapped torque. The first five clips are virtual experiments. The historical model ignores body collisions, speed limits, backlash and case contact. Sphere height minus radius measures wheel clearance. Lift time is cumulative across frames with any wheel clear, not continuous flight. Pitch and yaw travel sum motion in both directions.

Try #196 in the simulator with 34% of the new pitch command and 41% wheel command. Neck unchanged. It peaks at 0.370 and 0.359 N·m on the two surfaces and keeps the wheels down. This is a clearance candidate only. No physical test or actuator commands. Test the removable joint and review actual tracking before powered use.

The V8.9 neutral-head mesh sweep in 1° increments first finds rigid interference at −9° between lid and keyed beam and +9° between tub and beam. At ±11° motors also overlap the tub. Wire ends enter plug proxies by design. The rough sweep holds wheel and neck geometry fixed relative to their parents and cannot establish dynamic fit. Keep the current print for the reduced trial. For extra travel first explore local relief around the beam in the lid and tub. Preserve the beam keys. Check motor pockets before targeting 11°.

## Reproduce

Use the V9 Python environment with MuJoCo 4.2.0. Run discover.py, tame.py, verify.py and player.py from here with the existing Three.js dependency. Run node check.cjs for a Chrome smoke test. For clearance run extract.py in Blender then sweep.py with the V8.4 CAD environment and V8.4 on PYTHONPATH.

Seed 910, MAP-Elites, 55 batches of 64 three-second episodes, nominal ±18° soft joint limits (overshoot possible), pitch command amplitude 0.285 rad plus trim, wheel mixing gain 9. No change to controller force caps. Search on rear friction 0.25 rewards pitch travel, peak lift, lift duration and neck travel with a displacement penalty. Cells separate lift, pitch, yaw, path and joint excursions. Replays also use 0.50. Moves.csv has 319 winners × two surfaces × four command settings. The legacy 1.142 kg pre-CAD model and simplified visual geometry differ from the physical S22 assembly. verify.py checks three higher-friction peak gaps against MuJoCo forward kinematics. The player draws every fifth 4 ms sample.
