# V8.8 • PLA clamp frame trial

[Unsliced 00D plate](00D-frame-PLA.3mf) · [STL](88-Frame.stl) · [Original assembly](../V8.7/README.md)

Replace both 00C underside strips with one frame. Keep the tray, tub, four existing M3 × 8 screws and nuts. No additional metal. Two crossbars hold the strips together for one-handed alignment. The side ribs and transverse webs add 2 mm locally while keeping 1.6 mm under each screw head. Added solid volume is 0.72 cm³. The ribs end 0.2 mm above the modeled screw bottoms.

Print in your PLA at 100% scale, broad flat tub-contact face down, ribs up. Start with a 0.4 mm nozzle, 0.20 mm layers including first layer, five walls and solid infill. Preview eight base layers and ten additional rib layers. Use the filament maker's profile. No supports. Check cooled size 43 × 20 × 3.6 mm and four Ø3.5 holes on a 30 × 12 rectangle.

With an inert pack and dummy servo, hold the ribs outward under the floor. Start all four screws loosely. Check driver access, then snug diagonally by hand. Compare floor bow and frame slip against the original strips under the same gentle hand pressure. Mark the edges and check again after a day. Stop for movement, cracking, blocked ventilation or a distorted floor. Remove as one piece before sliding the tray.

The V8.7 assembly remains the Blender baseline. This separate print trial passed 157,959 sampled geometry checks including bounding-box exclusions. It does not establish strength, grip, airflow or PLA creep resistance. The vented floor and horn threads remain unqualified. No powered tests. Favor printed geometry and local solid layers before new metal reinforcement.

Run V8.7 extract.py in Blender first, then run build.py here with the V8.7 Python environment and V8.4 on PYTHONPATH.
