# Motion study 01 · Can Marc turn?

[MuJoCo model](ground.xml) · [Search script](movement.py) · [Paired trials](evaluation.csv) · [Sensitivity](sweep.csv)

From the repository root run `v8/rl/.venv/bin/python marc/v1/engineering/movement.py`. Uses NumPy and MuJoCo 4.2.0 in the existing PIP environment. Outputs are overwritten. The model runs at 500 Hz with 50 Hz actions. Each trial lasts 1.5 s. Reported speeds average the final 0.5 s and then six held-out seeds.

## Observations

| Command | Four fixed rubber tyres | Low-grip rear approximation |
|---|---:|---:|
| Straight 0.20 m/s | 0.2005 m/s | 0.2005 m/s |
| Arc +0.65 rad/s at 0.12 m/s | +0.0019 rad/s | +0.0932 rad/s |
| Pivot −0.80 rad/s | −0.0024 rad/s | −0.1708 rad/s |

These are results of the searched controller. It can track forward speed while missing nearly all commanded rotation. Conventional fixed rear wheels must slip sideways to turn. The low-grip test reduces friction in every direction, so it only tests sensitivity. Real omni wheels need explicit rollers or directional contact. Doubling limits and gains together improved the low-grip pivot to −0.453 rad/s. Quadrupling worsened it. This sweep cannot isolate torque from controller effects.

Assumptions include 1.27 kg total mass, simple collision boxes, flat plane, wheel radius 34 mm, 168 mm track, 111 mm wheelbase, rear wheels freely rolling on fixed axles, 0.035–0.060 N·m per driven wheel, friction 0.38–0.85 and simplified rolling losses. No bars moving, motor electrical dynamics, compliant tread, phone yaw, battery sag, encoder noise or lift balance. Cylinder contact, solver choices and friction strongly affect yaw. Validate against a physical rig before changing the appearance.

## Learning approach

Reused the PIP V8 idea of cross-entropy policy search. Four generations rank eight three-gain feedback policies and update from three elites. Inputs are wheel speed error, target wheel speeds and yaw error. Actions are clipped left/right torques. Cost combines speed error, yaw error and torque norm. Three training cases and six evaluation seeds are a smoke test. The seeds have now informed design and are no longer blind. This is direct policy search, not a trained neural balance controller. Do not copy the gains into physical firmware.

1. **Ground truth** — On a restrained, low-speed prototype log wheel rates, current, mass distribution, yaw and external video against floor markers. Compare hard floor and rug, both directions, straight, arcs and pivots. Try free rear omni rollers with a matching outer hub. Select on tracking, current, noise and repeatability.
2. **Calibrate** — Fit actuator delay, torque-speed curves, gearbox friction and lateral slip. Test timestep sensitivity. Compare a measured PI plus yaw-feedback controller against search on identical tasks.
3. **Lift simulator** — Replace locked bars with hinged links, accurate inertias and collision geometry. At 42° the pivot rises 30.8 mm but remains 34.2 mm behind the support axle. The mass centre must be measured relative to that axle. Solve for a feasible equilibrium and check wheel/head interference first.
4. **Reinforcement learning** — Start in simulation with a short supported weight transfer. Observe body gravity vector, gyro, wheel rates, bar angles/rates, yaw position, target speeds and previous actions. Train PPO to add bounded wheel and lift corrections to a stabilizing baseline. Keep hard limits outside the policy. Reward speed tracking, upright posture and controlled landings. Penalize excess current, slip, jerk, asymmetry and impact. Terminate on collision, falls or limits. Use simulated privileged states only in scoring.
5. **Transfer** — Randomize measured mass, friction, delay, voltage, backlash and noise. Reserve new floor layouts. Report falls, peak current, stopping distance, tracking and landing speed versus baseline. Test inference latency on S3, replay logs in shadow mode, then use a catch rig with dummy ballast. Keep learning offline. Never let an unvalidated policy drive the physical robot freely.
