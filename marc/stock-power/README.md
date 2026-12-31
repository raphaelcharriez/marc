# Stock battery review • Marc

**Decision.** No custom battery or RFQ. Keep the stock Palm 3S pack as the size reference only. Use the existing current-limited workshop supply for electrical characterization after the individual branches pass review. Battery operation stays on hold. No change to the printer queue.

| Published build | Evidence | Takeaway for Marc |
|---|---|---|
| [Stanford Pupper](https://pupper.readthedocs.io/en/latest/guide/operation.html) | Standard 2S LiPo, voltage telemetry and a recommended LiPo alarm | Supervised prototypes can rely on operator intervention. This is a warning strategy, not autonomous disconnect. |
| [OpenBot DIY](https://github.com/ob-f/OpenBot/blob/master/body/diy/README.md) | Smartphone robot with three 18650 cells in a holder and optional voltage sensing | Similar architecture, much larger battery bay. |
| [LeKiwi](https://github.com/SIGRobotics-UIUC/LeKiwi/blob/main/BOM.md) | 12 V branch lists a $32.99 KBT battery and a 5 V converter | Good stock pack pattern if space permits. [KBT 5200](https://www.kbt18650battery.com/products/kbt-12v-5200mah-rechargeable-li-ion-battery-bare-leads-wire-replacement-battery-pack-with-charger-compatible-with-12v-devices-rc-car-boat-robot-diy-led-light-strip-cctv-camera) lists built-in protection. |
| [Project Pixel](https://github.com/Justin-Riekehof/Robot-Project-Pixel-DIY-Humanoid/blob/main/README.md) | Feetech servo robot with 3S LiPo, XY-CD63 cutoff, fuse and buck | Similar load architecture. Its backpack gives room for the cutoff and switch. Pack voltage alone cannot establish individual cell limits. |

[Geometry screen](Space.csv) uses the V9.2 internal coordinate frame. We removed the mock pack, pack bridge and screws, ignored loose leads and kept the regulator reserve. A 2 mm solid occupancy grid rejected all 11,838 sampled placements of the smaller published KBT 5200 envelope (70 × 55 × 36 mm) and all 25,578 for the [KBT 2600](https://www.kbt18650battery.com/products/kbt-12v-2600mah-rechargeable-li-ion-battery-dc5521-male-connector-replacement-battery-pack-with-charger-compatible-with-12v-device-rc-car-boat-robot-diy-led-light-strip-cctv-camera) (73 × 56 × 20 mm). This axis-aligned screen does not rule out a redesign. It does not establish a fit for smaller packs. Use V9.5 gauges for the Palm envelope. Run space.py in the V9.5 CAD environment.

[FingerTech RB-Ftr-229](https://www.robotshop.com/products/fingertech-lipoly-voltage-checker-2-8s) is a possible workshop checker ($6.72 on demand). Its [alarm monitors individual cells](https://eu.robotshop.com/products/fingertech-lipoly-voltage-checker-2-8s). No automatic load interruption is documented. It is not included in robot costs.

[Active order list](Order.csv) supersedes V9.6. Existing conservative estimate remains $400.91 including example NYC tax before unresolved costs. Do not order the whole basket. Next record peak and steady current during a supported unloaded bench trial, then compare only catalog packs or protection systems with documented limits. No bespoke purchasing.
