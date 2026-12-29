# First order • office fit plus one drive channel

The [order CSV](First-order.csv) includes the same mechanical packs as the [office kit](../office/README.md). Buy them once. With a borrowed M3 screw, merchandise is $100.37 before the rocker and $129.35 with a confirmed $28.98 rocker. Add $5.96 if buying the M3 pack. Tax, shipping, filament, tools, power and interface hardware are additional. Recheck stock and Prime at checkout. An independently useful alternative is two motors, two leads, the board, driver and all four fit packs for $124.29, with neither servo.

## Single rocker decision

Target one FEETECH ST-3215-C018 in position mode. The [manufacturer catalog](https://www.feetechrc.com/Data/feetechrc/upload/file/20240706/2024%E9%A3%9E%E7%89%B9%E5%AE%A3%E4%BC%A0%E5%86%8C.pdf#page=9) lists 10 kgf·cm rated (0.98 N·m), 30 kgf·cm stall, 45 rpm and 2.7 A stall at 12 V. C001 is specified at 7.4 V. The rated torque is about 2.6 times the [0.38 N·m simulated screening limit](../marc/v8/lab/wild/README.md). That ratio assumes direct drive and gives no measured thermal or shock margin.

**Hold the Amazon rocker line until verified.** The [Geekstory listing](https://www.amazon.com/dp/B0GT8JHLLR) advertises 12 V and 30 kg·cm peak. It does not establish C018 identity. Request a label photo, supplier drawing, included horn and position-mode confirmation. Compare the 45.2 × 24.7 × 35 mm catalog dimensions against the gauge’s 45.22 × 24.72 × 32 mm case and 37.25 mm overall depth. Determine whether the 35 mm includes output features. Measure shaft center, spline, 14 mm four-hole pitch circle, mounting threads, plug exit and swept cable clearance before plates 04, 05 or either 08. Check the neck SG92R tabs, spline and 11 × 23 × 29 mm envelope independently.

## Proposed Waveshare ESP32-S3-Zero map

Use the headerless [Zero](https://www.waveshare.com/wiki/ESP32-S3-Zero). GPIO numbers are chip labels. Confirm board revision, underside pad access and USB plug clearance with the shelf and lid. No soldering to pads 14–16 is needed for the first motor and encoder checks.

| GPIO | Function |
|---|---|
| 1 | ADC1 battery monitor reservation. Leave disconnected pending divider and input protection. |
| 2 | DRV8833 nFAULT input with external 10 kΩ pull-up to 3.3 V |
| 4, 5 | AIN1, AIN2 left motor |
| 6, 7 | BIN1, BIN2 right motor |
| 8, 9 | Left encoder A, B |
| 10, 11 | Right encoder A, B |
| 12, 13 | SDA, SCL for polled [LSM6DSO](https://www.pololu.com/product/2798) at 3.3 V |
| 14 | Neck PWM, dedicated servo timer |
| 15 | Ear LED data, daisy chain with suitable level buffer |
| 16, 44 | Remapped UART1 TX, RX to serial bus adapter. GPIO44 is marked RX. Disable the UART0 console there. |

Reserve USB 19/20, onboard LED 21, boot straps 0/3/45/46 and boot console TX 43. Use USB CDC. Pads 14–16 need solder or pogo access. Check [Espressif startup guidance](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/schematic-checklist.html). This map assumes no IMU interrupt, separate ear channel or GPIO sleep control. The [DRV8833](https://www.pololu.com/product/2130) carrier pulls nSLEEP high. Confirm zero drive through reset with actuator power disconnected before any bench trial.

[Motor](https://www.pololu.com/product/5142) and [lead](https://www.pololu.com/product/4763) pin order is green ground, white B, yellow A, blue 3.3 V encoder supply, black M2, red M1. M1 and M2 go to the corresponding driver output pair. Verify connector numbering. The proposed motor rail is regulated 6 V. Never put 3S directly on the driver. Keep actuator supplies off the ESP32 regulator. Use common signal ground and check 3.3 V logic compatibility. Follow the exact [Waveshare Adapter A UART labels](https://docs.waveshare.com/Bus_Servo_Adapter_A/Product-Wiring-Example) when sourced. Do not attach the one-wire servo bus directly to the ESP32.

This order is for fit checks. It omits the second motor and cable ($32.95), adapter, power conversion and protection, wiring supplies, hub and mounting hardware. Keep the office prototype unpowered. Next compare the board to the Plate 00 blank, test plug access and confirm servo geometry before revising CAD.
