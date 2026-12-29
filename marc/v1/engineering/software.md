# Android and firmware contracts

The handset is BLE central for two peripherals. Prove simultaneous connections on the actual handset. Keep body control independent of ear availability.

## Phone app

Build a landscape Kotlin app. Use Compose Canvas to draw two amber capsules on black with blink, gaze and independent eyelids. Start with a local mood picker and a hold-to-drive screen. No cloud, camera or voice access required for the first test.

1. **Setup** — request nearby-device scan/connect permissions on Android 12+, handle older versions per [Android BLE permissions](https://developer.android.com/develop/connectivity/bluetooth/bt-permissions). Scan only during setup. Identify by distinct service UUIDs. Bind one body and one head during a physical pairing window. Require authenticated, encrypted access before enabling motion.
2. **Connection** — separate GATT queues and connection state for each board. Discover services, enable notifications, wait for acknowledgements. Restore face and lights on reconnect. Never restore motion or arming automatically. See [Android GATT](https://developer.android.com/develop/connectivity/bluetooth/ble/connect-gatt-server).
3. **Drive** — show actual left/right speeds, tilt, last command age, fault and link state. Hold to enable, spring joystick to centre. Cancel on pointer loss, pause, screen lock or stale telemetry. Send stop and disarm. Provide independent physical cutoff.
4. **Personality** — one state drives eyes, ear colours and optional yaw. Listening uses blue, thinking alternates violet, happy pulses amber, sleep fades down. Blend over 300 ms. Keep brightness capped. First test with manual moods, then add phone speech and opt-in perception. No direction-of-sound assumption.
5. **Logs** — phone monotonic time, device tick, sequence, requested and measured speed, gyro, actuator saturation, faults, resets and disconnects. Export locally for simulator calibration.

## Proposed BLE v1

Use custom UUID template `977eXXXX-5182-468b-b190-1bb9a73716a3`. Replace XXXX with 1000 body service, 1001 command, 1002 status, 1003 arm/stop, 2000 head service, 2001 lights, 2002 head status. Little endian. Signed angles in centidegrees. Byte 0 is protocol version 1. Byte 1 is sequence modulo 256. Reject wrong length, version, stale or duplicate packets. Reset sequence on fresh session after disarming. Always accept an authenticated stop.

| Payload after header | Format | Timing |
|---|---|---|
| Drive | forward mm/s, yaw mrad/s, head angle as three i16 | 20 Hz latest only, write without response |
| Arm/stop | u8 0 stop, 1 arm | Write with response, require local enable and neutral command |
| Body status | u32 tick ms, i16 L/R mm/s, pitch and roll, u16 fault bits, u8 armed | Notify 10 Hz |
| Lights | u8 pattern, left RGB, right RGB, u8 brightness, u16 period ms | On change, write with response |
| Head status | u8 pattern, u8 fault bits | On change and every second |

Example drive packet `01 07 64 00 00 00 00 00` requests 100 mm/s straight and centred head. No BLE lift command in this version. Lights example `01 08 00 FF 60 00 FF 60 00 19 00 00` requests steady amber at 25/255. Clamp brightness again on the head.

## Firmware

**S3** — Boot disabled and self-test IMU, driver and encoder plausibility. In grounded mode compute wheel targets v ± 0.084ω in m/s. Convert with measured wheel circumference and counts per wheel revolution. Run separate wheel PI loops locally at an initial 200 Hz with ramp limits, saturation and anti-windup. Start proportional only on blocks. BLE writes update a timestamped mailbox. If no fresh valid command for 250 ms, disconnect, driver fault, detected stall or loss of local enable, stop and latch disarmed. Measure actual stopping distance. Test a phone crash, stalled command stream, reboot, encoder unplug and cutoff. Use a hardware watchdog. Never rely on BLE for balance or emergency isolation.

**C3** — Animate from a local timer at 30 Hz. Clamp current via brightness and measured budget. Fade to dim neutral on disconnect. A head reset must never issue a motion request.

**Future lift** — Separate supported test mode only. Require calibrated absolute bar angles, software and physical stops, sensor freshness and a measured fail-safe landing strategy. Cutting torque while raised can cause a fall. Use mechanical support until passive or controlled descent is demonstrated.
