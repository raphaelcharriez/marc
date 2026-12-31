# V10 • Engineering gates

![Power bay](Power.png)
![Deck and rear ports](Deck.png)

The views show selected parts. Colored envelopes are space reservations only. [Checks.csv](Checks.csv) reports nominal mesh tests, including nine revised parts against running gear every 0.5° from −12° through +12°. No physical, thermal, wiring or loaded motion approval.

## Power proposal

Protected KBT 3S → coordinated MINI fuse close to pack → maintained rear switch → three branches with common return.

* Switched pack to C018. Reserve 1000 µF 25 V and a transient suppressor near the load. **No TVS approval.** [SMBJ14A](https://origin-savvis.littelfuse.com/~/media/electronics/datasheets/tvs_diodes/littelfuse_tvs_diode_smbj_datasheet.pdf.pdf) can clamp at 23.2 V under rated pulse conditions. Standoff does not establish a safe servo peak. Verify allowed transients, reverse energy, inrush, pack cutoff and fuse coordination before selecting parts. Keep 7.5 A provisional. Do not increase to 10 A through the 7.5 A jack.
* [Hobbywing 30607000](https://www.hobbywingdirect.com/products/ubec-5a-air) at 6 V for DRV8833, both #5142 motors and yaw. Confirm the actual MG90S variant permits 6 V. Bottom pad and paired floor tie slots, 50 × 17 × 10 mm.
* [HobbyKing 171001278-0](https://hobbyking.com/en_us/micro-bec-5v-2a.html) at 5 V for logic, four buffered ear LEDs and Feather, with IMU and encoder signals at 3.3 V. Separate regulation still shares ground. Require mutually exclusive USB and battery feeds with reverse-current blocking. Disconnect battery and isolate peripherals before USB service. Never feed 3S into Feather BAT. Logic board 12 × 12 × 7 on a slotted removable shelf. Check tie heads, insulation and physical retention.
* Five millimeters of empty space at each converter end passed. Actual bends, full harness, capacitor placement, strain relief, fuse PCB, thermal margin and service order remain unverified. Vents added below converters. Verify PLA temperature under load before enclosure.
* The belly opening is closed. Rear 12.9 × 19.2 mm opening references [Sigma 2B maintained](https://sigmaswitches.com/PDFs/pages/B2-2-SPST.pdf). Its tungsten and peak ratings do not confirm ≥10 A continuous DC motor duty. Confirm rated substitute, terminals, panel thickness and reach before printing. Do not treat this as a certified emergency stop.

## Controls

[Zero schematic](https://files.waveshare.com/wiki/ESP32-S3-Zero/ESP32-S3-Zero-Sch.pdf) exposes too few clean edge signals. [Feather #5323](https://www.adafruit.com/product/5323) replaces it. [Pins.csv](Pins.csv) maps 18 roles to 17 unique pads against [Espressif definitions](https://github.com/espressif/arduino-esp32/blob/master/variants/adafruit_feather_esp32s3/pins_arduino.h) and [Adafruit pinouts](https://learn.adafruit.com/adafruit-esp32-s3-feather/pinouts). Leave straps, USB, D13 LED and I²C pullups unused. TX and RX roles on GPIO39 require transmitter tri-state and half-duplex turnaround through #2595. Scope idle level, rise time and contention first. Validate pullups, ADC divider, motor shutdown on reset and USB isolation.

Rear +X USB tunnel aligned to a nominal centered connector on a headerless 52.5 × 23 × 7 envelope. Check actual socket height, plug reach, strain relief, antenna and boot-button access. The S22 side plug test uses its existing service port.

[TowerPro MG90S](https://towerpro.com.tw/product/mg90s-3/) case and conservative 12.4 × 32.5 tab span with assumed 2.5 thickness clear the frame in the modeled pose. The supplied horn is unknown. An 8 mm round sweep clears the stop, 10 mm collides. Confirm tab thickness, screw pattern, spline and tongue engagement before releasing the mount.

## Budget and regeneration

Bench rows total $151.70 before tax. Full worksheet $364.58 including allowances, $396.94 with example 8.875% tax, before blanks. Reuse the three M3 length packs and two wire lines only if already stocked for $364.95 taxed and $32.19 remaining pretax. Verify stock, shipping, open lines and checkout before purchase. Owned S22 and workshop tools excluded.

From this folder with Python, numpy and manifold3d run `python build.py` without optimization. Frozen component and neutral assembly meshes live in src. Run `python views.py` then `blender -b -P views.py` for images and `python pack.py` for the office archive. No legacy directory required.
