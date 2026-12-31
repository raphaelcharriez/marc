**Archived. Unsent custom inquiry retired. Use the [stock-only review](../stock-power/README.md).**

# Marc V9.6 • protection and purchase decision

**Hold the live battery order.** [Order register](Order.csv) · [Calculator](Budget.html) · [Scenarios](Scenarios.csv) · [Supplier draft](Quote.md) · [Existing harness map](Harness.csv)

## What can move forward

Start with the seven Fit first rows only if missing ($59.30 at saved prices). Keep V9.3 unpowered with the V9.5 cassette trial. Check the office for 12 M3 × 14 sockets, one M3 × 22 socket, two M3 × 40 sockets, and compatible wire. Borrowing is optional. Verify lengths, heads, bearing fit and condition before removing any purchase.

At the [NYC example rate](https://portal.311.nyc.gov/article/?kanumber=KA-01675) of 8.875%, $400 allows $367.39 taxable spend. With the high wire estimate, the priced robot reaches $368.23 before tax and $400.91 after. This excludes workshop equipment, phone and all Quote rows. The 18 AWG listing spans $3.99–9.99 by gauge. Confirm the selection at checkout. Amazon prices are historical. These are scenarios, not purchase quotes.

If all specified screws and wire are on hand and a custom pack replaces the $12.99 Palm pack, existing priced lines fall to $325.86 before tax. That leaves **$41.53 for the protected pack and all open costs combined**, including delivery under the calculator's tax assumption. Remove another row only if the supplier quote explicitly includes it. Keep separate budget for branch protection, insulation, mechanical retention, small electronics, filament if missing and shipping. Charger, adapter and input supply are workshop equipment.

## Cutoff screening

* [ServoCity 605038](https://www.servocity.com/low-voltage-cutoff-switch/) specifies a 9 V 3S threshold. A weak cell can be missed. For example 2.8 + 3.6 + 3.6 = 10.0 V. Do not substitute this or an audible alarm for individual cell protection.
* [BatterySpace 7671](https://www.batteryspace.com/Protection-Circuit-Module-PCB-for-11.1V-Li-Ion-Battery.aspx) specifies 7 A continuous and 2.40 ± 0.08 V overdischarge protection. Its 50 × 16 × 4 mm board stacked with the original 16.25 mm pack would exceed the 17.7 mm cavity height. The [Palm listing](https://palmbeachbots.com/products/palm-power-3s-300mah-xt30-gen2-65c-lipo-battery) does not verify that low a cutoff. Reject for this order.
* [TI BQ7791508](https://www.ti.com/lit/ds/symlink/bq77915.pdf#page=3) has a nominal 3.0 V undervoltage threshold and 4.5 s delay. It is an IC requiring a circuit, not a complete compatible load switch. No bare-board integration planned.
* [BatterySpace custom assemblies](https://www.batteryspace.com/custom-battery-pack.aspx) accepts prototype inquiries. The draft is unsent. Get a manufacturer's matched protected assembly specification and review its voltage limits, fault protection, fit and charging before order. Do not open a pack, modify cells or draw motor current through balance leads.

## Harness review

H01–H05 are on hold. The [Littelfuse MINI 297](https://www.littelfuse.com/assetdocs/littelfuse_datasheet_297_mini32v.pdf?assetguid=42c9dd21-a88e-4328-8e67-2f832444faf1) 7.5 A fuse and [0FHM0001XP holder](https://media.digikey.com/pdf/Data%20Sheets/Littelfuse%20PDFs/0FHM000x_MINI_Blade_Fuse_Holder.pdf) are matching comparison parts. No installation volume is reserved for this holder or switch. P087 represents only a connector. Before selecting a fuse, check the manufacturer's time-current curve, fault interruption, cold-start surge, permitted pack current, temperature and weakest branch. The 4.95 A model alone cannot establish a fuse rating. The existing XT30 pigtail has 20 AWG leads. Heavier wire elsewhere does not change their rating.

H06–H19 retain the V9.5 mockup labels. For length trials, reserve red/black 18 AWG for the main power route and 26 AWG for low-current signal mockups only. Existing paired encoder leads are already counted. Label both ends and measure slack through the full motion range before buying final lengths. Keep signal and power returns consistent with the supplier's protected output. Verify isolation with USB and charger disconnected. No energized trial or protected charging arrangement has been released.
