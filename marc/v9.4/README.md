# Marc V9.4 • power decision

[Editable budget](Budget.html) · [All shopping lines](Shopping.csv) · [Job 30](30-Power-space-PLA.3mf) · [Fit results](Clearance.csv)

**Continue unpowered assembly only.** V9.3 remains the mechanical build. This supplement replaces its proposed 6 V motor rail with a shared regulated 5 V candidate. The battery and charger are third-store price comparisons pending approval. Do not treat this as a released power harness.

## Buying decision

| Cumulative basket | USD before tax |
|---|---:|
| V9.3 priced items including held servo and translator | 285.68 |
| Add [Pololu 2851](https://www.pololu.com/product/2851/specs) and [2535 ear LEDs](https://www.pololu.com/product/2535/specs) | 326.47 |
| Add [Palm Power 3S 300 mAh](https://palmbeachbots.com/products/palm-power-3s-300mah-xt30-gen2-65c-lipo-battery) and [XT30 lead](https://palmbeachbots.com/products/xt30-connector-male-with-pigtail) | 340.85 |
| Add [B6 Neo](https://palmbeachbots.com/products/b6-neo-compact-smart-charger-for-1-6s-lipo-b6neo) and [adapter](https://palmbeachbots.com/products/xt30-charging-adapter-for-b6-neo) | 382.83 |

At the [NYC 8.875% rate](https://portal.311.nyc.gov/article/?kanumber=KA-01675) as an example, $371.10 for the robot leaves only $26.54 of additional taxable merchandise before reaching $400, assuming free shipping. With charging equipment the comparison reaches $416.81 before open items. Enter the actual delivery tax rate. No powered total is confirmed. Amazon prices are historical. Prime, delivery and stock are unverified. The S22 is owned. The charger counts as workshop equipment in the default view. If short, check existing fasteners and supplies first. Keep protection in the budget.

## One proposed topology

    Removable 3S LiPo, main + balance connectors
      │
      ├── off robot only → balance charger, separate from robot
      │
      └── robot main → source fuse → disconnect → protected distribution
                           per-cell monitoring and shutdown required
                      ├── battery voltage → C018 power only
                      └── D24V50F5 5 V
                          ├── DRV8833 VIN → two motor output pairs
                          ├── SG92R power, subject to actual servo spec
                          ├── ear pixel power and logic buffer supply
                          └── verified controller input → 3.3 V logic
    Common reference, separate actuator returns to distribution.
    No motor current through logic board or 2595. No wired phone power.

Keep the V9.3 signal map. GPIO 4/5 and 6/7 drive A and B. Encoder A/B use 8/9 left and 10/11 right. GPIO 12/13 serve the IMU, 14 neck PWM, 15 buffered ear data, 2 fault input with 10 kΩ pull-up. Leave GPIO1 isolated. GPIO16 single-wire open-drain through one translator channel is still a scope trial. Leave 44 free. Verify the servo DATA idle voltage before choosing the translator high reference. Never put battery voltage on that reference. Confirm board power input, avoid USB backfeed, and check controller resets with actuators disconnected.

The [C018 manual p.3](https://akizukidenshi.com/goodsaffix/STS3215-C018.pdf#page=3) gives 4–14 V, 0.9 A rated and 2.7 A stall at 12 V. A standard 3S pack reaches 12.6 V, leaving 1.4 V to the upper bound. Check braking spikes and isolation before release. The [DRV8833](https://www.pololu.com/product/2130) is limited to 10.8 V. Never feed it directly from 3S. Running the [6 V motors](https://www.pololu.com/product/5142/specs) at 5 V could reduce available speed and torque. Recheck movement timing after measuring loaded behavior.

## Current screen, not component ratings

Two motor stall estimates of 0.67 A each at 6 V plus four LEDs at 50 mA each, an assumed 1.5 A neck transient and 0.5 A logic allowance total 3.54 A on 5 V. At 10.5 V and an assumed 85% conversion efficiency that branch draws 1.98 A from the pack. Adding 2.97 A for the rocker (stall plus 10%) gives about 4.95 A. These are screening values, not a fuse selection. At 17.7 W output, 85% efficiency would dissipate 3.12 W. The buck's 5 A figure is thermally limited. Check simultaneous starts, brownout, output overshoot and enclosed temperature with a current-limited supply before relying on one rail.

## Fit and charging

1. Print job 30 in PLA as two loose gauges, 100%, 0.20 mm layers, no supports. P083 replaces P010 for this trial. P084 replaces P011. Never install printed gauges alongside the corresponding real parts.
2. The candidate pack body is approximately 46.25 × 19.5 × 16.25 mm when rotated. It exceeds the old dummy height by 0.25 mm. P083 reserves 50 × 23 × 17.5 mm starting at the old floor. Only 0.5 mm remains to the bridge above this gauge. P084 models 18.5 × 30 × 22 mm installed, with its shortest side across the bay. Check solder, insulation, cooling, actual leads, bending and connector exit separately. Neither gauge is a mount.
3. Remove the head, lid and electronics shelf, park the logic leads and remove the pack bridge for vertical extraction. The buck also needs the interface bridge out. The nominal 60 mm lift in 1 mm steps clears these paths after disassembly. No quick external battery access. Do not squeeze a pouch under the bridge.
4. The proposed pack lists a balance lead but no verified automatic protection or charge-current rating. Confirm the actual balance connector and polarity, manufacturer current limit, compatible charger input supply and exact [SkyRC instructions](https://www.skyrc.com/b6neo) before use. Charge only disconnected and out of Marc, supervised on a noncombustible surface with the matching standard LiPo 3S balance program. Do not use LiHV mode. Never charge a swollen or damaged pack. A balance charger does not provide onboard discharge protection.
5. Keep battery purchase on hold until a noncompressive removable carrier, per-cell cutoff, DC fuse and disconnect, insulated harness and regulator mounting are sized and checked. Measure actual load and lead ratings before picking protection. No charger, live pack or power board has been tested.

Reproduce with V9.1 neutral.npz, V9.2 and V8.4 on PYTHONPATH using the CAD environment. Run fit.py then budget.py. The CAD screen replaces the older tub and beam, removes the dummy cable and checks solid envelopes only.
