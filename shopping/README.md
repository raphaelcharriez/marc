# Buying for Marc

[V10 first order by supplier](../marc/v10/First-Order.md) · [Full worksheet](../marc/v10/Order.csv)

## Historical buying notes

[Stock power review](../marc/stock-power/README.md) · Catalog parts only. V9.6 supplier inquiry retired. No battery purchase or live commissioning yet.

[V9.5 order review](../marc/v9.5/README.md) · [Jobs 30–31 and budget](../office/archive/Marc-V95.zip). Palm Beach Bots approved. Charging equipment is workshop cost. Verify dummy cassette and harness access. Automatic per-cell protection, fuse and total still open.

[V9.4 power supplement](../marc/v9.4/README.md) · [Budget and gauge ZIP](../office/archive/Marc-V94.zip) · [Updated shopping lines](../marc/v9.4/Shopping.csv). Keep V9.3 unpowered. Trial 5 V motor rail supersedes 6 V planning. Check P083/P084 with mock leads. Battery supplier and protection unresolved.

**Current dry-build kit • V9.3**　[Office ZIP](../office/archive/Marc-V93.zip) · [Bench guide](../marc/v9.3/README.md) · [Shopping CSV](../marc/v9.3/Shopping.csv) · [Changelog](../CHANGELOG.md)

Use job 01 first. The 29 numbered jobs replace the older queues for this trial. C018 fit and powered hardware remain on hold. Earlier kits below are historical references.

---

[Expanded first order and GPIO plan](First-order.md) • One drive sample, SG92R neck and S3-Zero for fit checks. FEETECH C018 selected as rocker target. Amazon identity and physical fit remain pending. The office kit alone requires no motor purchase.

[Open the calculator](https://raphaelcharriez.github.io/marc/marc/v8/V8.4/Two-stores.html) · [Prices, quantities and store links](../marc/v8/V8.4/Prime-Pololu.csv) · [Fasteners by joint](../marc/v8/V8.4/Hardware.csv)

Use the V8.4 CSV as the source of record. These are historical US price estimates. Check Prime availability, pack sizes, tax and shipping to New York at checkout.

1. Start with Plate 00, your PETG and calipers. Have a 623 bearing, M3 hardware and neck washer available for fit checks.
2. Check the conditional rows against measured parts before ordering. Keep the STS3215 alternate on hold until the exact voltage, spline and geometry are confirmed.
3. Recalculate against the $400 robot target excluding the phone and tools. The fit subtotal excludes battery, protection, regulation, bus hardware, LEDs and harness. A complete powered build has no verified total yet.

## Before committing to full packs

- Compare one neck servo and a single 0.50 mm shim with the listed kits. Check the actual case, mounting tabs, horn, current and washer dimensions first. The wheel shell still uses four trial M2.5 × 8 fasteners. Keep them until an alternative joint is tested.
- Map both motor channels, fault signal, encoders, IMU, servo bus, neck PWM, ear LEDs and battery sensing to usable pins on the exact S3 board. Verify boot behavior, pad access and USB routing with the intended plug and lid in place. The bare-board gauge only checks the envelope.
- Reprice the complete powered configuration after these checks. Keep the servo and power hardware on hold until the interfaces are confirmed.
