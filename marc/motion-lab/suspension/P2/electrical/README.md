# Marc P2 | Coordinated drive and rocker bench

[Wiring diagram](wiring.svg) · [Simulated peek log](simulated-peek.csv) · [Test results](tests.log)

The Mac coordinates the two USB links every 50 ms. The Feather reads quadrature and adjusts PWM locally about every 25 ms. Bus Servo Adapter A handles the ST3215 serial bus. The commands overlap in time. USB scheduling is asynchronous. This bench version uses the standard **12 V ST3215**, one servo with ID 1, factory speed units and position mode. Do not use this supply setup on the 7.4 V model. There is no spring compensation or learned policy in this controller.

## 1. Wire with power disconnected

Use the P2 fixed top fixture, lockout spacers, supported rocker, wheels clear and a guard. Check axle retention, horn engagement, harness slack and neutral clearance first. Keep a physical stop within reach. Use a suitably DC-rated latching cutoff that opens the positive feeds to **both** actuator supplies independently of USB. Verify it with a meter before connecting either motor. Support the rocker mechanically because torque-off allows gravity motion. The D12 button is only a software hold-to-run control. Never rely on it to interrupt power.

* Mac USB 1 supplies the [Feather #5477](https://www.adafruit.com/product/5477). Use [board labels](https://learn.adafruit.com/adafruit-esp32-s3-feather/pinouts), not raw GPIO numbers. Remove the P1 manual switch from both driver inputs before connecting the Feather.
* Wheel bench supply → cutoff pole 1 → [Pololu #2130](https://www.pololu.com/product/2130) VIN. Use regulated 5.0 V for this controller, starting at a 0.15 A supply limit with no load. Connect its negative return directly to driver GND and connect Feather GND to that ground. Do not power the motor through USB or the Feather. The supply limit is a starting precaution. It does not measure winding current. The stock carrier has no active current limiting. If the supply limits, disable power and inspect.
* Mac USB 2 → [Waveshare Bus Servo Adapter A](https://docs.waveshare.com/ST3215_Servo/Serial-Debugging-Tool-Use), jumper B. Use the matching keyed bus lead to the servo. Supply a separate regulated 12 V through cutoff pole 2 to adapter DC input with the matching return. Use a protected supply and wiring rated for the [12 V model’s 2.7 A stall current](https://docs.waveshare.com/ST3215_Servo). Avoid stalls. Never connect 12 V to the Feather or wheel circuit. No UART jumper wires between boards.
* Normally open momentary button between D12 and Feather GND. Hold only when prompted. Keep hands outside the mechanism.

| Feather | Connection |
|---|---|
| D5, D6 | AIN1, AIN2 respectively |
| D11 | SLP. The carrier has its own pull-up, so sleep alone is not a hardware stop |
| D9, D10 | Encoder A yellow pin 3, B white pin 2 |
| 3V, GND | Encoder blue pin 4 and green pin 1 |
| D12 | Button to ground |

Use only the [Pololu #4763 cable](https://www.pololu.com/product/4763) color mapping. Red pin 6 goes to AOUT1 and black pin 5 goes to AOUT2. **Black is a switched motor lead.** Reference instruments to ground. See the [motor datasheet, page 2](https://www.pololu.com/file/0J1487/pololu-micro-metal-gearmotors-rev-6-2.pdf). Keep channel B unused.

## 2. Install without actuator power

Use the [CircuitPython build for Feather ESP32-S3 4 MB flash / 2 MB PSRAM](https://circuitpython.org/board/adafruit_feather_esp32s3_4mbflash_2mbpsram/). Back up existing CIRCUITPY files first. Copy the three files inside feather to the root of CIRCUITPY. Eject and power-cycle the board to run boot.py. This enables the [second USB serial port](https://docs.circuitpython.org/en/latest/shared-bindings/usb_cdc/index.html). Inspect the console for startup errors or safe mode. The program uses [rotaryio with divisor 1](https://docs.circuitpython.org/en/latest/shared-bindings/rotaryio/index.html) and the board watchdog. Do not edit files, reset or open the REPL with motor power on.

On the Mac from this directory use the existing .venv if present. For a fresh copy run the following.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python marc.py ports
```

Identify each port by plugging in one board at a time. On macOS use the /dev/cu.* entries. Use the Feather **data** port, not its console. The speed of the servo link is 1000000 baud. Substitute your paths below. Close competing serial apps.

```sh
PY=.venv/bin/python
D=/dev/cu.usbmodem_REPLACE_DATA
S=/dev/cu.usbserial_REPLACE_ADAPTER
"$PY" marc.py inspect --drive "$D"
```

The Feather should report IDLE. Hold and release D12 while repeating inspect to verify the second field changes between 1 and 0. The remaining fields are sequence, raw encoder count, RPM × 10 and duty × 1000. RPM updates only during runs. Inspect sends no motion or torque writes.

## 3. Commission separately

1. Keep servo power disconnected. Test the cutoff, clamp the unloaded assembly and mechanically restrain rocker pitch without touching the wheels. Enable only the wheel rail. Start with the command below. Keep the button released until prompted, then hold. Release immediately for any abnormal motion. Disconnect power before touching the mechanism.

```sh
"$PY" marc.py wheel --drive "$D" --armed
```

2. Confirm the front wheel turns and the rear spins freely by hand with power off. Check the CSV for a positive count during forward motion. If DIRECTION appears, confirm actual direction, cable mapping and encoder polarity. Swap only D9 and D10 with power disconnected if the encoder phase is reversed. STALL may indicate binding, insufficient start torque or missing feedback. Investigate before retrying. Never defeat the guards. For the #5142, 12 × 210.59 gives about 2527 quadrature edges per output turn.
3. Disconnect wheel power. Check the servo uncoupled with its body secured. Verify ID, variant and position mode before attaching the horn. Servo power-up can cause movement. Use inspect for feedback and stop to request torque off. The host accepts only 9.0–12.6 V telemetry and temperatures below 50 °C as conservative bench gates. The two commands below need the adapter and servo powered.

```sh
"$PY" marc.py inspect --servo "$S"
"$PY" marc.py stop --servo "$S"
```

4. With torque released and power disconnected for mechanical work, index the horn and support the rocker level. Verify your chosen neutral reading uncoupled, then confirm the same reading in the supported assembly with inspect. Record this actual tick value. Never assume 2048 or copy the simulated value. Verify clearance on both sides of neutral. If power-up moves the horn, stop and resolve that before coupling. The script requires feedback within four ticks of your chosen neutral and rejects wraparound or incompatible angle limits.
5. Enter the recorded value when prompted. Keep the wheel rail disconnected and Feather USB connected for the hold button. Verify the first nod uncoupled before repeating with the mechanism supported. Do not rigidly clamp the rocker against the servo.

```sh
read -r CENTER
"$PY" marc.py nod --drive "$D" --servo "$S" --center "$CENTER" --armed
```

6. After both isolated checks pass, enable both rails with the suspension still locked. Run **one command at a time**, inspect the CSV and remove power before mechanical inspection. Start with peek. Never start a routine on the floor.

```sh
"$PY" marc.py peek --drive "$D" --servo "$S" --center "$CENTER" --armed
"$PY" marc.py giggle --drive "$D" --servo "$S" --center "$CENTER" --armed
```

| Command | Duration | Wheel target | Rocker target |
|---|---:|---|---|
| wheel | 1.7 s | 10 rpm | Off |
| nod | 2.6 s | Off | ±10 ticks, about 0.88° |
| peek | 3.8 s | 12 rpm out, pause, reverse | +12 to −10 ticks |
| giggle | 3.2 s | 10–14 rpm forward | Two small nods, ±9 ticks |

These are hand-authored low-amplitude tests. Check measured speed, direction, drift, supply current and neutral return. The CSV has no wheel current sensor. Record measured supply current separately. Only fit springs after lockout tests pass. The 3.86 Hz simulation gesture exceeds this fixture’s validated experience and is excluded.

## Stop behavior and limits

Release D12 or press Ctrl-C for an ordinary stop. The host requests drive stop and servo torque off on exit. A separate stop command works only when the ports are available. **Use the physical cutoff immediately on unexpected motion, communication loss or an unconfirmed stop.** If the Mac crashes, the cable disconnects or the adapter fails, the servo can hold its last goal indefinitely. The Feather checks for a command gap over 220 ms, button release, speed above 40 rpm, reverse feedback, a 180 ms low-speed window and a seven-second run limit. It caps duty at 38%. Loss of the Feather alone does not directly interrupt servo power. These software checks are not safety-rated.

The host checks servo replies, position error, voltage, temperature and status. It expects write acknowledgments. See the [Waveshare memory map](https://docs.waveshare.com/Memory_Map_Explanation/ST_Servo_Memory_Map_Explanation). Only torque and goal/speed RAM writes are used. The speed field is 60, with physical speed dependent on servo configuration. No center calibration, ID changes or permanent configuration writes. A rejected reply requires shutdown and diagnosis, not a retry with guards removed.

## Reproduce the offline checks

```sh
.venv/bin/python -m unittest -v test_bench
.venv/bin/python serial_test.py
```

The first test uses a synthetic encoder and a simulated servo. The second exercises two local pseudoterminals with real pySerial framing at 115200 on both virtual links and a simulated clock. The real adapter uses 1 Mbps. The CSV bundled here is synthetic. These tests do not execute the device-specific CircuitPython drivers, confirm actual USB latency or verify current, mechanical travel or stopping time. No physical module was connected during development.
