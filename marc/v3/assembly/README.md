# Marc V3.7 · Assembly review

Open Marc-3.7.blend in Blender 5.2. Select frames 1–5 individually. Each is a separate camera setup. Exploded offsets illustrate part groups only. They do not simulate disassembly.

1. Marc — assembled in neutral with the S23 face.
2. Exploded — bezel, handset, bridges, ears, shell, rear panel, collar and wheel modules.
3. Body — upper covers hidden. Blue battery gauge, orange regulator, lavender bus adapter, teal protection, brick fuse bay. Green boards retain their prior sizing envelopes.
4. Head — rear panel hidden. The green C3 is shown at its installed position. It travels with the panel during service.
5. Stack — electronics separated vertically for access review.

## Cable study

The Harness collection shows 20 proposed corridors. Red indicates power, blue logic or motor harnesses, gold servo or UART, violet ear pixels. Each 1.4 mm diameter line represents a path, including some multiwire bundles. Endpoints indicate component neighborhoods. Use integration/harness.csv for circuit assignments. The S23 has no wired connection.

checks.csv records overlaps above 0.001 cubic mm between round-ended route segments and solids or previous routes at neutral. Entries are at intended terminals. Real plugs, actual bundle diameters, bend radii, clips, strain relief and wheel and neck motion remain unverified. The head view assumes the future contact dock. The first fixture still uses a loose keyed lead with the head separate.

Collar37.stl adds two 2.6 mm radial ports to the V3.4 contact bores. Print as an unpowered coupon. Check bridging and remove burrs. Confirm insulation, sleeve termination and contact travel on the bench. Do not drill into installed contacts. The port geometry is provisional. Deck36.stl repeats the shortened controller supports from V3.6.

## Service trials

Remove power and support the assembly. Use inert gauges only. Remove fasteners and disconnect all crossing wires before testing each independent motion. The three movements in service.csv were sampled at 1 mm increments with cables excluded. No solid intersections above 0.001 cubic mm were found.

- Move rear cover and C3 together 45 mm toward +X. Plan a disconnect accessible through the first opening before attaching real wires.
- Support the cassette and lower the dummy pack with it 42 mm toward −Z. Check strap clearance and unplug access.
- Lift deck, controller, IMU, driver, cowl and complete head together 54 mm toward +Z. The regulator and adapter stay below. Check hardware access and strain relief before committing to mounts.

No enclosure thermal, live electrical, strength or balance tests have been performed. The V3.6 complete estimate remains $431.15 including reserve and excluding the S23. No additional hardware priced here.

## Rebuild

Keep sibling folders together. From assembly run check.py using Python with numpy and manifold3d, then run Blender in background with -P build.py. The source uses V3.3 and V3.4 scene meshes and V3.6 dimensions. Use a copy to preserve the packaged renders.
