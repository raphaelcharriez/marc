# Electrical layout

## Bench first

Use the phone's own battery and a separate USB supply for each development board. Use a current-limited motor supply matched to the motors. Connect the body logic ground and motor driver ground. Keep motor current out of breadboards and the controller. Leave wheel power off during programming. Do not connect an external 5 V feed to a board already powered over USB unless its specific power path supports both.

## Installed layout under study

~~~text
Protected removable pack with matching external charger
  + → fuse near pack → master switch → distribution
      ├─ actuator cut switch → drive supply → dual H bridge → L/R motors
      │                      → servo regulator → yaw + L/R lift
      ├─ logic regulator → S3 body board → IMU, encoders
      └─ protected 5 V converter → current limit + head presence switch
          → neck loop → rotating dock (+5 V, GND)
              ├─ C3 board + LED branch
              └─ USB source module → phone (later)
  − → return distribution → separate returns from each branch
~~~

Use a latching, accessible actuator cutoff rated for DC load. Support raised bars mechanically before cutting power. Route each supply with its own return. Use keyed plugs, strain relief, and no exposed live contacts. Switch dock power on only after seating and off before release. Test with dummy loads first. The two contacts do not carry data. The phone needs a compliant USB source with charge negotiation. Never splice raw power into its connector. Start with separate phone charging and remove the pack for charging. Single-port charging is an unresolved design task.

## Body harness · proposed ESP32-S3-DevKitC-1 GPIO numbers

| Plug | Connection | Notes |
|---|---|---|
| J1 | Logic supply → board 5V/GND when installed | Confirm board revision and input limits first |
| J2 | GPIO8 SDA, 9 SCL, 3V3, GND → 3.3 V I²C IMU breakout | Rigid chassis mounting, label forward axis, verify pull-ups |
| J3 | GPIO4,5 → AIN1,AIN2 and GPIO6,7 → BIN1,BIN2 | Dual brushed driver. Keep inputs inactive at reset with hardware pull-downs |
| J4 | Motor rail + and return → driver VIN/GND | Local capacitors per carrier. Measure switching transients |
| J5/J6 | AOUT1/2 → left motor, BOUT1/2 → right motor | Twist each pair, record positive forward polarity |
| J7/J8 | GPIO10,11 left A/B, GPIO12,13 right A/B plus sensor power and ground | Select encoders with 3.3 V outputs or translate. Each bar needs two motor wires plus four encoder wires |
| J9 | GPIO14 → neck PWM, servo supply and return | Check signal threshold. Servo drives yaw through a bearing-supported plate |
| J10/J11 | GPIO15,16 → left/right lift PWM, servo power and return | Future feedback servos. GPIO1,2 reserved for 0–3.3 V angle feedback. Confirm actual sensor range |
| J12 | GPIO17 → driver fault input on MCU, GPIO18 → enable control | Use 3.3 V pull-up on open-drain fault. Verify sleep polarity and onboard pulls. Hardware cutoff works independently |
| J13 | GPIO21 → dock presence input | Body-mounted microswitch, pull-up to 3.3 V, active low. Separate physical switch controls dock power |

Labels are a proposed harness, not a PCB pinout. GPIO17 reads the driver's fault output. Provide pulldowns or gating that actually hold outputs off through reset. Keep USB pins free. Verify [Espressif board headers](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s3/user-guide/esp32-s3-devkitc-1.html) against the purchased module. Use an external current monitor during tests. No battery percentage until a gauge is installed.

## Head harness

Use one ESP32-C3 development board with GPIO4 exposed and four 5 V addressable RGB pixels. Route GPIO4 → 5 V 74AHCT125 input 1A, tie active-low 1OE to GND, 1Y → 330 Ω → first DIN. Tie unused inputs to a defined level and disable unused channels. Fit 100 nF at the buffer, 500–1000 µF rated at least 6.3 V across the 5 V LED entry with correct polarity. Connect DOUT → DIN in order L0, L1, R0, R1. All pixels share 5 V and GND in parallel. Use a removable three-wire connector for each ear plus a return data wire from the left ear to the right. Start at 10% brightness. See [Adafruit LED wiring guidance](https://learn.adafruit.com/adafruit-neopixel-uberguide/best-practices).

Budget 4 × 60 mA = 240 mA as a preliminary full-white allowance. Confirm the exact LED specification. Add board peak current and any USB source load. For example, a 1.5 A phone input plus 0.24 A lights and a 0.4 A board allowance already totals 2.14 A before margin. Size contacts for the entire load per pole, including inrush. Verify voltage at the head under load and check contact temperature. The C3 is optional if a data wire through the neck becomes acceptable.

## Parts and sizing gates

- Two brushed gearmotors with quadrature encoders. At 68 mm wheel diameter, 0.20 m/s requires 56 rpm at the wheel under load. For a belt, multiply by the reduction ratio for gearbox output rpm. Compare output torque at that speed. The simulated torque limit is an assumption.
- One candidate [Pololu DRV8833 carrier](https://www.pololu.com/product/2130) operates at 2.7–10.8 V and is rated 1.2 A continuous and 2 A peak per channel. Reject it if either motor's demand at maximum supply exceeds the design limits. Check starting, stalled and simultaneous loads, thermal derating and braking voltage. See [Pololu motor sizing](https://www.pololu.com/docs/0J73/4.1). A nominal 3S lithium pack can exceed this driver's voltage limit.
- One yaw actuator and two feedback lift actuators later. At 1 kg supported mass and 46 mm lever, the ideal static moment shared equally is 0.226 N·m per side at lift onset. Use measured load and worst geometry, friction, acceleration and continuous holding limits. A stall figure is insufficient.
- Choose pack and converters after logging current. Estimate input watts by summing each rail's V × A divided by efficiency. Runtime in hours ≈ usable Wh divided by average input W. Verify fault current, wire, switch, connector, fuse, thermal limits and regeneration handling before connecting a pack. Use a finished protected pack and its specified charger.
- Check the specific handset against [Google's Pixel 4a battery notice](https://support.google.com/pixelphone/answer/15701861?hl=en). Keep damaged or swollen phones out of the build. Test temperature with the real display and processing load before enclosing or charging.
