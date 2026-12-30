# Marc V8.5 • hidden rocker interface

**Print the gauge first.** The S22 shell and battery stay in place. A headerless [Pololu #2595](https://www.pololu.com/product/2595/specs) ($3.49 listed) fits under the electronics bridge. The ESP32-S3 handles half-duplex communication. The board only translates logic levels. Keep the Waveshare adapter available for standalone setup and diagnostics.

![Cutaway showing the blue logic and orange rocker routes](Routing.png)

[Blender assembly](Marc-V8.5.blend) · [Unsliced plate 07S](07S-interface-PETG.3mf) · [Collision checks](checks.csv) · [Cable paths](routes.json)

## Dry fit with power disconnected

1. After Plate 00 calibration, import 07S as two separate objects in mm at 100%. Alternatively use the two top-level STLs. Use dry PETG, 0.4 mm nozzle, 0.16 mm layers, 0.20 mm first layer, four walls, flat backs down and no supports. Preview the slots and holes. Keep the 07 shelf and PACK bridge. Replace only the Bay bridge. Existing structural print holds still apply.
2. Measure the 16 × 93 × 5.6 mm bridge, 2.48 mm through holes on 87 mm centers and 10.16 × 12.7 × 2.04 mm dummy. Record actual dimensions. Use the existing screws without forcing alignment.
3. Trial a 4.5 × 11 × 2 mm insulating adhesive pad under the bridge with the dummy between the stops. Check grip and remove the dummy before installing a board. Measure the actual populated board and solder tails on both faces. Keep them insulated and within the 15 × 14 × 8.7 mm local reserve. Omit headers. Avoid clamping components with a strap.
4. Mock up both cables. Allow extra length for motion and strain relief beyond the modeled 76 mm rocker and 68 mm logic paths. Sweep slowly from −8° to +8° with the mechanism disconnected from drive power. Stop for rubbing, tension or lift.
5. **Before lifting the battery**, disconnect and park the blue logic lead clear of the pack, then follow the V8.4 shelf removal procedure. The installed lead crosses the extraction path. Check the entire lift with a dummy pack. Resolve any pinch point before using a real battery.

![Underside exploded view with insulating pad and teal board proxy](Bridge.png)

## Signal trial only

Follow the [ESP-IDF single-pin UART guidance](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/peripherals/uart.html), [translator circuit](https://www.pololu.com/product/2595) and [C018 manual, pages 4 and 8](https://akizukidenshi.com/goodsaffix/STS3215-C018.pdf#page=4). The manual shows active buffers. This passive alternative needs separate validation.

| Connection | V8.5 trial |
|---|---|
| UART1 TX and RX | Route both internally to GPIO16, open drain with pull-up, then one LV channel. Leave GPIO44 disconnected. Confirm idle release before attaching the servo. |
| LV reference | 3.3 V |
| Matching HV channel | C018 DATA only |
| HV reference | Verify the bus idle voltage and allowable levels first. Use regulated 5 V only if confirmed compatible. Never apply 12 V here. |
| Ground | Common return at harness for controller, logic supply and servo |
| Servo power | Separate protected supply for the 12 V C018. Keep motor current off the translator and controller. Power routing remains open. |

1. Secure the unloaded servo with horn removed and torque disabled. With the external adapter alone, verify model, ID, baud and signal levels. Confirm 8N1. Start at a supported lower baud such as 38,400 if configurable. Disconnect the adapter completely before attaching the trial interface.
2. Scope both sides through boot, reset and power sequencing. Check for backfeeding, line contention and valid levels (servo high 2–5 V, low 0–0.45 V). Account for local echo and allow the reply after the last stop bit. Use one master.
3. At each rate log at least 1,000 read-only ID queries, framing errors, timeouts and checksum failures. Require zero errors and stable edges at the sampling point. Repeat with the final harness. Defer powered motion until power and mechanical checks pass.
4. Factory 1 Mbps is uncertain. At an assumed 100 pF, a 10 kΩ pull-up takes about 1.39 µs to reach 75%, versus 0.50 µs to mid-bit. [RC estimates](rise.csv) are illustrative. If margins fail, retain the external adapter and evaluate an active buffered board.

## Evidence and limits

Run fit.py in the V8.4 CAD Python environment, then scene.py and compare.py in Blender background mode. The saved assembly preserves 246 inherited meshes and placements at frame 1. The three replacements cover the previous board proxy, bridge and rocker route. The geometry directory is for scene import only.

14,291 sampled pair checks showed zero modeled intersection. These include 1° pitch steps, a 0.35 mm extra logic route allowance against legacy parts and bridge, a 50 mm insertion trial against selected neighbors and a 60 mm extraction trial for a 58 × 31 × 16 mm battery proxy against new parts with the lead parked. Intended terminations are excluded. Samples cannot guarantee continuous clearance. Connectors, restraint hardware, actual solder joints, slack, power wiring and manufacturing tolerances still need physical checks. The [rocker horn and mount](../../../shopping/Rocker.md) remain on hold.
