# Marc | Module 01 benchmark

**No physical readings have been recorded.** [Video](demo/stretch/Preview.mp4) and [results](demo/stretch/winners.json) use the simulated P2 controller rig and synthetic spring measurements. The video multiplies fitted commands by three for simulation only.

## Where to begin

Read [Electrical.md](Electrical.md) for the P2 fixture, power cutoff, wiring, controller setup and neutral checks. This folder includes the same controller and firmware. Keep the roller clear, rocker supported, cover off and lock spacers installed for powered capture. Keep both actuator rails off while wiring. Software stop cannot remove servo power after a connection failure. Use the physical cutoff. There is no auto-run or upload of discovered moves.

In this workspace the run helper uses the existing simulation and serial environments. From an extracted copy use Python 3.12, run `python3 -m venv .venv` and `.venv/bin/python -m pip install -r requirements.txt`. Start in the directory containing this file.

```sh
./run status.py
./run marc.py ports
```

Use the data port on the Feather and the separate Bus Servo Adapter A port. Set D, S and CENTER as described in Electrical.md. Use only your measured neutral. Use the commands below **individually** in the appropriate fixture configuration. Each invocation captures exactly one trial. There is a fresh button press for each run. Repeat each stage three times, pausing to review the setup and cooldown. Do not paste all commands as a sequence.

| Stage | Setup and command |
|---|---|
| 1 · Wheel tracking | Servo disconnected, rocker mechanically supported. `./run record.py wheel --drive "$D" --armed` |
| 2 · Rocker response | Wheel rail off, Feather on, rocker coupled only after separate neutral verification. `./run record.py nod --drive "$D" --servo "$S" --center "$CENTER" --armed` |
| 3 · Reversal validation | After both isolated checks, enable both rails. `./run record.py peek --drive "$D" --servo "$S" --center "$CENTER" --armed` |
| 4 · Repeated motion validation | Inspect fasteners and wiring first. `./run record.py giggle --drive "$D" --servo "$S" --center "$CENTER" --armed` |

These replace the logging commands in Electrical.md for the campaign. Use marc.py for port discovery, read-only inspection and auxiliary stop. Record only the fully assembled locked P2 fixture. Keep uncoupled setup tests outside the campaign. Run `./run status.py` between stages. A completed trace gets a timestamped hardware subfolder and a checksum. Preserve raw files. Aborted traces are retained separately and ignored. Quarantine rejected folders outside hardware after reviewing the cause. Move the entire dataset aside before a different hardware configuration. Fill hardware/notes.csv with instrument readings when available. There is no power meter, external angle sensor or lateral position sensor in these logs.

## Optional spring bench

Power off, remove the locks, fit the springs and use the separate S1.1 compression fixture with the carrier supported. Load the plates evenly. Record total supported mass including the fixture and both spring gaps in hardware/spring.csv. Use load then unload, with at least four strictly ordered masses per direction spanning 100 g or more. Stay clear of the 15.4 and 19.8 mm stops. Stop on binding or uneven compression. The demo CSV illustrates the format. Never copy its measurements into hardware.

The fit uses the force versus mean compression slope for the pair on one side, checks both directions and rejects excessive slope disagreement. Empty input retains a labeled catalog estimate of 1040 N/m per side. Damping, friction and preload still require separate tests. Notes on power, external backlash and tire slip are descriptive only.

## Fit and search

```sh
./run bench.py hardware
./run explore.py hardware
```

Both re-read the traces and refuse incomplete datasets. The search also refits from raw data. Treat old output files as stale if a new analysis fails. For offline rehearsal use demo in place of hardware. No serial access occurs during fitting or search.

* profile.json contains each run's summary, sample gaps, RPM error, angular error, maximum duty and net revolutions. First-order response parameters are gain, time constant in seconds and command delay in seconds. Wheel-only and nod-only data train separate models. Peek and giggle provide held-out RMSE in RPM and servo ticks. The acceptance gates of 4 RPM and 5 ticks are initial engineering choices, not operating limits. Timestamps are host samples near 20 Hz. Sub-sample timing estimates and parameters at the grid boundaries are poorly resolved.
* search.csv contains 240 seeded sinusoidal candidates. The three scores favor turning, out-and-back travel and repeated pitch with limited drift. winners.json retests each selection across nine combinations of rear friction and damping. It records checks in damping order 6, 2, 12 N·s/m, each with friction 0.15, 0.25, 0.4. Metrics are pass, yaw span, cumulative yaw, pitch span, cumulative pitch, peak planar excursion, final displacement, peak slide stroke, wheel gap estimate and floor clearance estimate. Units are degrees and mm. The gates are 2 mm stroke, 3 mm floor margin, 0.38 Nm modeled rocker torque, 6 mm wheel gap and 4° absolute rocker deflection.
* MuJoCo uses one 55 g servo on each slider, ±2.2 mm travel, ideal centered preload and mirrored module parameters. The fitted responses filter desired wheel speeds and rocker goals. Existing simulated load dynamics still apply. Differences in loaded torque, traction, actuator lag and true mass distribution can change the result substantially. CAD collision geometry, cable tension and thermal limits are absent. The full-robot model is an extrapolation from one unloaded module. Poses are visualization data only.
* `./run explore.py demo --stretch` triples the filtered targets in a separate directory. This is outside the fitted envelope. No routine in marc.py consumes these results. Even the standard search uses continuous targets with no hardware deadband. Do not stream pose files to the fixture.

## Render and verify

After a successful search, substitute the chosen output folder after the double dash. The Blender file uses Marc's existing outer shell. The camera follows some translation over a 50 mm grid.

```sh
/Applications/Blender.app/Contents/MacOS/Blender -b Marc-4.1.blend -t 8 -P render.py -- hardware
ffmpeg -framerate 25 -i hardware/frames/%04d.png -vf 'eq=gamma=1.1:brightness=0.03' -c:v libx264 -pix_fmt yuv420p hardware/Preview.mp4
./run -m unittest -v test_pipeline test_bench
./run serial_test.py
```

[Verification log](verification.txt). The simulated rig is deterministic. No measured battery life, physical speed, floor performance or safety validation can be inferred from the preview.
