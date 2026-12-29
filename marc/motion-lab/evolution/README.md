# Marc • Mechanical search 01

[Film](Marc-evolution.mp4) · [Training and selection](ranking.csv) · [Controller transfer](transfer.csv)

Aim for the original silhouette. Keep the 111 mm wheelbase, 168 mm track, 68 mm wheels, two powered front wheels, phone head and 1.125 kg model mass. Hold neck yaw neutral. Test every combination of pivot displacement (4 mm forward, stock, 4 mm aft), 82 g battery displacement (6 mm forward, stock, 6 mm aft) and rear friction coefficient (0.15, 0.25, 0.40). ID 13 is stock.

## Three discoveries

| Start | Style | Trained on | Nominal behavior |
|---|---|---|---|
| 0 s | 0 Twister | 21, pivot 4 mm aft, stock battery, 0.15 | 97° heading span with 244° cumulative turning inside a 29 mm radius |
| 3.2 s | 1 Hiccups | 22, pivot 4 mm aft, stock battery, 0.25 | 11.6° pitch span, 107° cumulative pitch, 49 mm peak excursion |
| 6.4 s | 2 Hot Feet | 6, pivot 4 mm forward, battery 6 mm forward, 0.15 | Alternating rear wheel lifts up to 11.3 mm, 50 mm end displacement |

Each clip resets. Peak gap uses wheel center height minus radius. Travel sums absolute angle changes at 80 ms intervals. The camera partially tracks body translation over a 50 mm grid.

## Keep the original geometry for now

Freeze the three selected policies and run each on every variant. Mean reward across four perturbed conditions follows. Compare within each column only.

| Variant | Twister | Hiccups | Hot Feet |
|---|---:|---:|---:|
| Stock 13 | 8.47 | 11.25 | 9.92 |
| Stock geometry, lower rear grip 12 | 9.50 | 11.57 | 10.05 |
| Best per column | 9.65 | 11.57 | 10.35 |

Try interchangeable rear tread finishes first. Measure yaw, drift and coast distance on the same floor with identical drive commands. These coefficient values are simulation hypotheses. Avoid transferring these controllers to hardware. The dynamics omit internal collisions, actual servo speed limits, wiring and heat. The film applies simulated transforms to stock surfaces. Relocated mounting features and clearances have not been modeled or validated.

## Experiment

Each design and style trained separately for five updates of eight episodes using Gaussian parameter exploration and a rank-based policy gradient. The 18 parameters control oscillation rates, phases, amplitudes, offsets and velocity feedback. The common envelope fades out before the 3.2 s trial ends. Rewards favor yaw travel and range, pitch and fore-aft travel, or diagonal wheel gap changes and turning. Penalties include drift, excessive tilt, large gaps and high rocker torque. No reference trajectory. Rapid vibration can score well. The three objectives and oscillatory policy family constrain discovery.

3,240 training episodes. For each best training policy, repeat nominal and score four combinations of grip multiplier, drive voltage and latency (0.85/4.75/40 ms, 1.15/5.05/0 ms, 0.93/5.05/40 ms and 1.07/4.75/0 ms). Select by mean perturbed reward. Transfer uses these same four conditions. One seed per style, shared across designs. Selection scores are exploratory and do not establish performance on unseen conditions.

From marc/motion-lab run ../../lab/.venv/bin/python evolve.py then ../../lab/.venv/bin/python showcase.py. Run Blender in background with ../v4/mechanical/Marc-4.1.blend and -P evolution/render.py. Encode evolution/frames/%04d.png at 25 fps. The results.json rows follow ranking.csv through peak_Nm, then policy parameters and five metric arrays (three scores followed by yaw_span through peak_Nm).
