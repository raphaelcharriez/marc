# Marc V9.5 • battery fit and order review

[Order register](Order.csv) · [Budget](Budget.html) · [Dry harness map](Harness.csv) · [Job 31](31-Retention-PLA.3mf)

**Hold the live battery order.** Palm Beach Bots is approved. The B6 Neo, adapter and charger input source are workshop costs. The dated Amazon estimates require checkout confirmation. Do not buy duplicate fit hardware already on hand.

## Order sequence

1. Filter Order.csv to Fit first. The seven original fit packs total $59.30 if none is owned. Print V9.3 job 01 first. Verify the two assortments against Hardware.csv in the V9.3 kit.
2. After fit and Verify layout are conditional groups. The original P14 horn and SG92R checks still apply. Hold includes a candidate manual switch. Quote means unresolved or use existing stock only if verified. Enter actual line totals in Budget.html. Exclude workshop items.
3. At 8.875% estimated tax, priced robot lines of $349.74 reach $380.78. Allow at most $17.65 more taxable spending including shipping. The 10 unpriced robot lines cannot be treated as zero. If existing office M3 hardware covers the dedicated 14, 22 and 40 mm socket packs, the saving would be $18.44 before tax. Confirm 12, 1 and 2 screws respectively before removing those rows. Do not drop protection to save cost.

## Job 31 • dummy fit

![Removable cassette and dummy gauges](Retention.png)

Use the V9.2 tub and the P083 and P084 gauges from job 30. Job 31 adds a teal tray, orange roof and a loose dark plug keep-out. The light gray block is the regulator allowance. The renders show the trial parts, not a connected harness.

1. Print all three PLA objects separately at 100% with the flat bases down, 0.4 mm nozzle, 0.20 mm layers, four walls and solid base. Preview the side notch and screw clearance. Check the 0.8 mm tray floor for warping. Reject sharp edges.
2. Seat P085 in the empty bay, notch toward regulator. Place P083 inside. Use P086 **instead of** P058, reusing its two M3 × 10 fasteners on the existing posts. Verify post contact without compressing the insert. The 17.5 mm dummy leaves just 0.2 mm nominal to the roof. Stop if the roof bows or the dummy binds.
3. Place P087 over the notched end as a loose 22 × 12 × 8 mm connector reserve. Trial cords through both openings. Park the logic lead and verify the removable shelf lifts without pulling them. Remove the loose blocks before moving Marc.
4. Take off the head, neck, lid, electronics shelf and wiring mockups. Remove the plug gauge and both roof screws before lifting the roof, dummy and tray separately. Check Fit.csv. At 1 mm increments for 60 mm the separate envelopes cleared the remaining model. Real connector sweep, tolerances, shock and liner retention remain open.

![Installed gauges](Installed.png)

The [proposed pack](https://palmbeachbots.com/products/palm-power-3s-300mah-xt30-gen2-65c-lipo-battery) is approximately 46.25 × 19.5 × 16.25 mm rotated. The printed cavity is 50.6 × 23.6 × 17.7 mm. The pack is smaller than the dummy. Verify its seams, wires, insulation and noncompressive restraint on measured dimensions before any use. Loose hard gauges cannot validate a soft pouch.

## Electrical hold points

The [Palm alarm](https://palmbeachbots.com/products/battery-low-voltage-alarm-2s-3s-lipo) sounds at 9.9 V total on 3S. It provides no documented automatic per-cell disconnect. The [FingerTech switch](https://palmbeachbots.com/products/fingertech-mini-power-switch) is a manual candidate only. Its insulated mounting, external tool access and load rating remain to be verified. Neither device substitutes for source fault protection.

The proposed topology retains the V9.4 shared 5 V rail. Use H01–H19 for unpowered routing only. The 4.95 A design screen is not a fuse rating. Require documented pack limits, compatible per-cell discharge protection and an appropriate DC fault interrupt rating. Verify the complete harness including branch wiring, connector ratings, isolation, control of restart after cutoff and regulator thermal margin before approving live use. Do not modify the pack, route load current through the balance connector or rely on the ESP32 for protection. GPIO1 and 44 stay unused. Off-robot charging only, subject to the pack manufacturer's approved balance program and current limits.

Run frame.py using V9.4 CAD dependencies. Run order.py to refresh the purchase register and calculator. Original V9.3 and V9.4 kits remain unchanged.
