# Marc V3.5 · Electrical prototype

**Design review only.** No hardware has been powered. Keep the lift, battery and spring dock disconnected. Keep wheels off the table, bars mechanically pinned and the phone out during electrical tests. Losing power can drop the bars.

[Power map](power.svg) · [Point-to-point connections](harness.csv) · [Costed parts](purchase.csv)

## Buying decision

The whole robot estimates at **$542.56**, $142.56 over the $400 ceiling. The optional bench subset costs **$367.64** including the entire $55 New York tax, freight and iteration allowance. That leaves $32.36. It assumes access to a current-limited DC supply, meter, scope, printer and tools. The Galaxy S23 is excluded. The additional $174.92 covers deferred parts with no second shipping reserve. Treat allowances as estimates. Check availability of both controllers, actual freight and tax before checkout. No purchase authorized by this file.

Replacing the old $35 power allowance with $159.85 adds $124.85. Motor leads add $6, passives add $5 and the separate dock allocation adds $8.
The CSV carries forward V3.3 pricing where indicated. The head hardware allowance covers the screw sets, pads, thrust washer, straps and horn adaptation in V3.4. Confirm grip lengths after dry assembly. Rebuild with python3 build.py alongside the original chassis budget.

## Power tree

J01 positive → inline F1 at source → input protection → accessible maintained DC-rated disconnect S1 → individually fused converter inputs. All negatives return to a common distribution point. Run paired supply and return to each branch. Keep motor current out of controller ground traces. Use insulated screw terminals with ferrules for the fixture. J02–04 are converter outputs. Protect individual load feeds including the head separately. Select fuse curves, DC interrupt capacity, conductor sizes and switch ratings against measured inrush, source fault current and weakest connector before connecting loads. Keep S1 reachable from outside the test stand. No decorative side switch required.

|Output|Candidate|Engineering check|
|---|---|---|
|J02|[5 V #2851](https://www.pololu.com/product/2851)|Initial allocation 1 A body and 2 A head including 240 mA pixel allowance. Measure yaw startup, contact drop and MCU brownout.|
|J03|[6 V #2859](https://www.pololu.com/product/2859)|Two [5142 motors](https://www.pololu.com/product/5142) at 0.67 A stall each give 1.34 A total. Avoid stalls.|
|J04|[9 V #4094](https://www.pololu.com/product/4094)|5 A candidate only. Two [12 V ST3215](https://docs.waveshare.com/ST3215_Servo) reach 5.4 A combined at quoted stall. No assumed torque or current scaling at 9 V. Qualify a larger supply if needed.|

At the provisional 3 A, 1.34 A and 5.4 A loads the total is 71.64 W. At 10.5 V and assumed 85% efficiency that means about 8 A input. This is a sizing scenario, not a fuse selection. Check dropout at pack low voltage, temperatures inside the shell, regenerative overshoot on deceleration and rail decay after disconnect. Specify a suitable energy sink or clamp from measurements before running loaded. A full 3S pack already reaches the lift servo's 12.6 V ceiling. Do not feed it directly. No raw battery on J02 or J03.

## Harness conventions

Circuit numbers are project terminal labels except J08/J09 which use actual [Pololu #4763 pin numbers](https://www.pololu.com/product/4763). Never assume mating-face order from the table. Label both ends and continuity-test each conductor. Left and right are Marc's own. GPIO numbers are raw chip numbers from the [Feather variant](https://raw.githubusercontent.com/espressif/arduino-esp32/master/variants/adafruit_feather_esp32s3/pins_arduino.h) and [QT Py guide](https://learn.adafruit.com/adafruit-qt-py-esp32-c3-wifi-dev-board/pinouts).

* J05 and J14 use regulated USB power-only leads. Unplug external power and isolate peripheral signals for programming. No concurrent USB host or LiPo connection. The phone runs on its own battery and maintains independent BLE links. No neck data wires.
* J07 uses [DRV8833 #2130](https://www.pololu.com/product/2130). Add 10 kΩ pulldowns on all four inputs and 10 kΩ pullup on FLT to Feather 3V3. SLP is pulled high on the carrier. It provides no default lockout. Start with inputs low for coast. Use one PWM input per channel with the other low, ramp to zero before reversing. Route the SH leads clear of lift pivots. Confirm motor and encoder signs separately, then invert mirrored signs in software. Rear wheels remain passive.
* J10 uses [BNO085 SPI](https://learn.adafruit.com/adafruit-9-dof-orientation-imu-fusion-breakout-bno085?view=all). Strap both mode pins high before boot. Retain INT and RST. Mount rigidly to the body and record axis signs before enabling feedback.
* J11 uses [Waveshare 25514](https://docs.waveshare.com/Bus_Servo_Adapter_A) in UART mode. Leave USB disconnected. Confirm the board's TX/RX direction and logic levels before connecting. If needed use fixed-direction level translation per line matched to measured logic domains. Never drive S3 inputs above 3.3 V. Feed the adapter at its marked terminal. Use signal and common ground with separate fused servo power feeds, isolating the adapter's servo V+ from those feeds. Configure one unloaded servo at a time with unique ID, verify baud and read back position before coupling. Test torque-off behavior during lost packets and reset. No automatic rearm.
* J06 bench bypass uses a keyed two-wire lead directly to the loose head fixture. For the future dock use insulated sleeves in the 3.3 mm holes, recessed contacts and a local normally open presence switch gating a current-limited high-side switch. Require keyed alignment, rated compression and current, and strain relief across ±25° yaw. Disconnect power before removal. Neither interlock nor contacts are qualified.
* J15/J16 share a 74AHCT125 at 5 V. Pin 14 to 5 V, 7 to ground, 100 nF across them. Ground 1 and 4. Data enters 2 and exits 3. Servo PWM enters 5 and exits 6. Add 10 kΩ pulldowns at both inputs. Tie 10 and 13 high, 9 and 12 low, leave 8 and 11 open. Verify SG92R supply rating on the received unit before applying 5 V. Start with horn removed. Establish neutral and mechanical limits before fitting the inverted drive.
* [Pixel chain](https://learn.adafruit.com/adafruit-neopixel-uberguide/best-practices) uses 330 Ω near first DIN, 1000 µF ≥10 V across head supply observing polarity and 100 nF per bare pixel. Connect DOUT to next DIN in order L0 → L1 → R0 → R1. Start dim amber, use blue for listening and violet for thinking. Blank on lost link. Check pixel board fit in each shoe.

## Release checks

1. Dry-fit the 42 × 33 mm adapter, three converter boards, fuses, switch, buffer and plug bend radii on an external fixture. V3.3 has no confirmed internal allocation for these. Verify insulation and polarity with source unplugged.
2. With loads disconnected, bring up one converter at a time from a current-limited 12 V bench supply. Verify polarity, voltage under dummy load, S1 isolation and discharge. Check no unintended return through USB. Stop on unexpected heating, oscillation or voltage excursions.
3. Test controllers individually, then IMU and hand-turned encoder counts with drive power off. Test LEDs and unloaded yaw separately. Scope the far end of J06 while yaw starts. Reject resets or out-of-range supply voltage.
4. Require explicit software arm and a fresh command stream before applying wheel PWM. Proposed watchdog timeout 250 ms. On stale commands, fault or reset coast both wheels, inhibit new movement and require rearm. Check one suspended wheel at low duty, then both. Record polarity, current and stopping time. Prove S1 cuts all actuator branches without BLE. This prototype disconnect is not a safety-rated emergency stop.
5. Defer battery operation until per-cell undervoltage cutoff with latched manual restart, overcurrent and reverse protection, fuse coordination, thermal and braking tests pass. Design for conservative shutdown by 3.5 V on any cell under load pending pack-specific confirmation. Sense all cells via a compatible protected monitor. Pack average alone can hide imbalance. Remove and disconnect the pack for supervised 3S LiPo balance charging with matched main and balance leads per [Tattu instructions](https://genstattu.com/content/instock/Lipo-Manual.pdf). Never charge a damaged or swollen pack. Charge the removed S23 separately.
