# Marc V3.6 · Internal fit study

![Centre section](section.svg)

The shell, wheel system, lift axes and head stay unchanged. Use Deck36.stl in place of chassis part 14 for a dry fit. Keep the original deck for comparison. No battery or powered motion during assembly. All dimensions in mm.

## First print

1. Print the deck flat face down as exported at 100% in the same rigid material as the chassis. Print one each of the five rectangular gauges. They are oriented flat for printing. Label the identical side blocks. Use positions.csv for installed centres and dimensions in the chassis frame.
2. Place the Cell gauge flat in the cassette with inert side spacers. The narrower 2S pack needs positive retention, lead clearance and a new restraint before use. Seat the UBEC dummy above it lengthwise under the Feather. The two S3 seats are shortened 1.5 mm. Use the original slots and temporary ties for the board. Check USB access. Do not clamp the regulator against the cell.
3. Place UART on edge at the rear, 42 across and 33 high. Put the two 26 × 24 × 15 envelopes in the front side bays. Confirm deck closure, dummy cassette removal and free cable travel with loose mock leads. Do not force a seat. No permanent mounts for the new blocks are included.
4. Measure the actual boards with plugs and insulation. Record the minimum gap on each side. Reject contact or pressure on the pack. The 1.55 gaps are geometric only. Heat transfer from the regulator to the cell must be tested with a thermal dummy before accepting this layout.

Run fit.py from this directory with numpy and manifold3d alongside the existing chassis, head and electrical folders. It checks static mesh intersections for each new block against V3.3 scene parts excluding the old pack, the V3.4 cowl and preceding blocks. clearance.csv lists pairs within 5 mm. Zero at the cassette floor is intentional. The previous IMU envelope is reserved. Adapter depth, fuse and protection sizes are design limits. Harness bends, antenna keep-out, switch accessibility, moving sweeps, restraints and thermal performance remain open.

## Wiring changes supersede V3.5

**Never connect the old 12 V fixture or 3S pack to this layout.** Use harness.csv. The fixture assumes an existing current-limited 7.4 V supply with suitable transient protection. J01 → F1 → protection → accessible maintained S1 → separate protected lift and UBEC branches with common star return. S1 cuts both branches. Keep all loads disconnected until polarity and output voltage have been measured. No simultaneous USB host power.

- J04 feeds the adapter and each lift servo separately from the switched input. Only use the [6–12.6 V ST3215](https://docs.waveshare.com/ST3215_Servo). The similarly named 7.4 V variant cannot take 8.4 V. Confirm low-voltage operation of the [25514 adapter](https://docs.waveshare.com/Bus_Servo_Adapter_A) and UART signal levels. Test one disconnected horn at a time. Measure torque with a supported fixture across the intended voltage range before coupling. Retain V3.5 stop and rearm requirements.
- J02 and J03 share one [Hobbywing 5 A UBEC](https://www.helidirect.com/collections/hobbywing/products/hobbywing-5-0-7-4v-5a-15a-ubec-air-v2-2-8s) set to 5 V with separate fused runs. J03 powers DRV VIN. The original 3 A logic/head allocation plus 1.34 A drive reference leaves 0.66 A nominal margin. This does not establish dynamic stability. Start with dummy loads. Scope the controller and drive rails during wheel starts, stops and yaw. Reject resets, excess ripple, regenerative overvoltage or overheating. Expect lower wheel speed and torque. Retune steering after tests.
- J10 changes to [LSM6DS3TR-C SPI](https://learn.adafruit.com/adafruit-lsm6ds3tr-c-6-dof-accel-gyro-imu/pinouts). GPIO14 is spare. Use accelerometer and gyro fusion in firmware. Absolute magnetic heading is unavailable. Check mounting holes and board size. Keep J06 on a temporary keyed fixture lead. Spring dock remains unqualified.
- Mobile use requires a matched standard 2S pack, external balance charger, individual cell monitoring with latched cutoff, overcurrent protection, DC-rated wiring and disconnect, and tested braking energy management. Pack SKU, protection circuit, cutoff settings, fuse values and connectors remain unresolved. Require manual rearm after undervoltage shutdown. Support the bars mechanically whenever testing.

## Cost decision

V3.5 $542.56 less $105.85 for three converters plus $13.99 for one UBEC and $19.55 savings on the [IMU](https://www.adafruit.com/product/4503) gives $431.15. The fixture includes both lift servos and the $55 reserve. The $77.99 mobile increment includes the pack, charger, spring dock and protection allocation. The fixture assumes existing tools, a suitable protected supply and S23. If an appropriate charger can be borrowed and a keyed removable lead replaces the spring dock, the conditional total is $398.15 assuming the lead fits the harness allowance. Preserve protection and the reserve. No substitutions approved or purchases made. Prices include carried estimates and availability is unconfirmed.
