# Marc V9 • movement first

[Open the interactive bench](https://raphaelcharriez.github.io/marc/marc/v9/Studio.html) or download [Studio.html](Studio.html) for offline use. [All 3,846 runs](Replay.csv) · [Original animation player](../v8/lab/wild/Marc-Wild.html)

Start with Boomerang for a low-effort reference, Popcorn for maximum cumulative pitch among the original two-surface passes and #372 at 85% wheel command for an extra bounce. Double take is the highest peak among the original 198 passes. These are simulation candidates only.

| Trial | Pass both surfaces |
|---|---:|
| Original | 198 |
| Head shell +50 g | 183 |
| Wheel velocity commands ×0.85 | 276 |

The reduced-wheel set includes every original pass. On the higher-friction surface #372 drops from 175.5 to 165.6 mA in the drive proxy while cumulative pitch changes from 74.7° to 74.3°. Wheel travel and timing relative to the body can change. Try this scale selectively. Keep the faster original when the path matters. Adding head mass is a separate sensitivity test.

## What to print

Keep the V8.8 frame and V8.9 lug samples. Avoid thickening the head. Check neutral play in the disc first, then witness-mark the cradle against the floor. If pitch reversals get lost, compare the 0.10 and 0.16 mm lug fits before adding material. If the tray moves, prioritize a printed locating stop at the vent interface. If lug roots show whitening, add a matching root fillet and socket relief. The simulation cannot locate actual PLA stress. No new structural print is required for this study.

Double take peaks at 0.363 N·m, roughly 14 N per lug with four sharing or 55 N if one contacts first at 6.55 mm radius. These are ideal static equivalents. Validate the unpowered interface using the [V8.9 procedure](../v8/V8.9/README.md) before any powered test.

## Reproduce

Run python replay.py with NumPy and mujoco==4.2.0. The bank contains 641 MAP-Elites policies from the [single-rocker search](../v8/lab/wild/README.md). This is the historical 1.142 kg pre-CAD model with S23 allowance, not measured S22 hardware. No private ratings or new training. The simulator resets for each three-second run, 750 steps at 4 ms, rear friction 0.25 and 0.50. Original peaks and pass flags are checked against archive.csv. The wheel scale defaults to 1.0. The head trial adds 50 g to the shell row only.

Peak and RMS are absolute hinge effort from the original position controller with 9 N·m/rad stiffness, 0.28 N·m·s/rad damping and 0.48 N·m limit. They include trim. The 0.38 N·m screen and 168 mA drive proxy are historical selection criteria, not hardware ratings. Other filters include travel envelope, angles and wheel lift. Pitch travel sums absolute body pitch changes at 20 ms intervals. No printed compliance, backlash, motor speed curve, impact stress or fatigue model. The plotted traces are downsampled, while reported peaks use every step.
