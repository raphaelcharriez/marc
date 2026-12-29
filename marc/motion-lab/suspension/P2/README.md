# Marc P2 | Integrated right wheel module

[Open the animation](motion.mp4) · [Hardware list](Parts.md) · [Wheel assembly and motor test](Drive.md)

![Cover installed](outside.png)
![Inside with top plate hidden](open.png)

This bench fixture combines the P1 front drive and rear idler with the S1.1 sliding bearing carrier and an ST3215 rocker. The top plate bolts to a rigid support. The slides move the servo and bearing together. The horn turns the wheel arm through a boss and backer on the bearing inner race. The rocker does not hang directly on the servo shaft. This describes the intended load path, which still needs a physical load test.

## Changes from P1

Remove the vise tab, long bridge screws, bridge collars and bridge nuts. Retain the long rear axle and its collar. The old bridge fasteners intersected the carrier and keeper. The new bridge takes independent M3 inserts from both ends. The cover has a 1 mm internal relief for the front screw tip, giving 0.5 mm nominal axial clearance and leaving 1 mm of skin. Keep the cover off during powered tests. It is for appearance checks only. A permanent cover latch is still needed.

If P1 and S1.1 are already printed, keep the axle, drive and suspension parts except the P1 bridge and S1.1 bench top. Print A for the gauges and B for the replacement parts. Do not reuse the old cover.

## Print at 100% in mm

A through E are generic 3MF geometry. Open as objects and select your actual printer, nozzle, supports and filament. Try PETG with a 0.4 mm nozzle, four walls and 0.16 mm layers for rigid pieces. Check bridged pockets, bearing shoulders, slide bores and stop sleeves in preview. No plate has been sliced or printed.

* **A-Gauges**. First place the 20 mm ring against the actual horn. Check all four holes on the 14 mm circle and the 6.7 mm center relief. Check the three insert bores, Ø3.96, 4.08 and 4.20 mm in ascending X. The bridge uses 4.08. Test an insert before committing. The large gauge has Ø13.05, 13.15 and 13.25 bearing seats from left to right with the hex recess on the right. Wheel seats use 13.15. Check the actual Pololu hub against the disc. The disc is a working part.
* **B-Integration**. Bench top, replacement bridge, pivot boss, backer and optional cover.
* **C-Suspension**. Right carrier and keeper, bottom plate, paired stop sleeves, lower rings, nut spacers and alternate locking spacers.
* **D-Drive**. Rigid wheel parts, plates and rear collar.
* **E-TPU**. Front tread in firm TPU. Check retention by hand.

## Assembly order

1. Inspect the actual [Waveshare drawing and servo variant](https://docs.waveshare.com/ST3215_Servo). Verify the horn hole threads, center fastener head, servo case mounting depth, cable exit and both connector bodies. Do not force any screw. Record the unit's unloaded center position with the horn uncoupled before installing the rocker. Power down before any mechanical work.
2. Install four inserts flush in P2_bridge, one per end of each through passage. From the chassis side use two M3 × 6 button heads in the existing 01 recesses to secure the bridge before installing the pivot. Verify the heads stay recessed. The two M3 × 8 screws are reserved for 02. Check pullout resistance on a coupon.
3. Set the 6804 into the carrier from outside, supporting its outer race. Check the keeper fit and five flush screws. Seat the backer between the horn and inner race and the boss through the inner race from outside, flange against 01. Mock up the servo and carrier first. Two screws through the carrier at X 57, vertical ±10.25 mm, retain the modeled case. Fit the keeper after these screws. The 3 mm nominal horn stand-off and 1 mm backer are critical. Verify the stack closes without loading the bearing axially or trapping a seal. The two case screws are a provisional torque reaction. Check for movement before any load.
4. Fit the rocker to the centered horn with the wheels level. Four nominal M2 × 14 screws pass through 01, boss and backer into the horn. Verify the actual thread and depth first. Nominal engagement is only 2.1 mm. Confirm the horn center screw remains accessible. Check the carrier has room at both ends and the keeper clears the inner plate. Do not lever a connected servo to sweep the arm.
5. [Assemble the drive](Drive.md) without power. For easier access, fit the motor to 01 before coupling the horn if needed. Close the outer plate last. Use metal axle sleeves and spacers. The drive and servo leads need independent strain relief. Leave a service loop for pitch and vertical travel.
6. Fit two 39.70 mm Ø4 brass guides into the 0.6 mm sockets on the top and bottom plates. Mount the M3 × 50 flat screws from above, through the guides and lower plate, then the 2 mm nut spacers and nuts. First lock the suspension with a 17.6 mm upper and 3.6 mm lower lock spacer per guide. No springs in lockout mode.
7. For spring mode remove both locks per guide. Capture each spring above its moving land with a 15.4 mm stop inside it. Place one 1.4 mm lower ring below the land. Keep the plates captured while compressing the springs. Confirm both guides slide without sticking and the spring never binds. Bench top mounting holes take M4 through bolts on 41 × 15 mm centers. Keep the bench bracket and leads clear of the servo plug and moving wheels.

## Test in stages

Start with a clear guard, an accessible power cutoff and wheels suspended. Stop on binding, heat, unexpected current, slip or witness mark drift. Keep hands away while powered.

1. With the horn disconnected and the slide locked, check clearance manually with a supported arm. Verify return and clearance again with free slides and dummy load. The unloaded bench hangs against a stop. Do not attempt the previous giggle routine.
2. Test the drive only with the rocker mechanically supported. Use the separate 3.3 V current-limited test described in Drive.md. Disconnect it before testing the servo.
3. Use the [Waveshare Bus Servo Adapter A procedure](https://docs.waveshare.com/ST3215_Servo/Serial-Debugging-Tool-Use) for the rocker. USB carries data. Supply the adapter separately according to the exact servo variant. Never apply the servo rail to the wheel motor, encoder or DRV8833. Read position before enabling torque. Verify the intended position and direction uncoupled. Do not assume a default center or write permanent calibration values. With the suspension locked and drive off, begin at the measured neutral and test a slow one-degree excursion each way. Check position feedback, current, case mounts and wiring. Stop if the command direction, indexing or actual position is wrong.
4. Repeat with the springs fitted only after the previous stages pass. Hold a fixed verified angle before briefly pulsing the drive. Test combined movement only after the guides, horn fasteners, clearance and cable routing have been physically confirmed. No automatic startup or powered motion is included.

## Scope of verification

The original P1 parts were compared against S1.1 before changes. The revised [sweep](sweep.csv) samples both sides, five slide positions from −2.2 to +2.2 mm and 13 rocker positions from −8° to +4° in 1° steps. Positive slide raises the wheel assembly relative to the deck. Positive rocker angle raises the front axle in chassis coordinates. Each right-hand moving group is mirrored against the corresponding full chassis side, with board and connector envelopes. Nominal overlaps above 0.002 mm³ are reported. The separate bench plates were checked at three slide heights and the same angles. The animation shows commanded geometry with the stationary top and cover hidden. It does not simulate spring forces or motor dynamics.

The model simplifies the case shoulder, set screw, threads, keeper screw tips, connectors and fastener clearances. No tolerance stack, flexible cable sweep, wheel runout, thermal or load qualification. The smallest nominal cover gap is 0.5 mm at the front bolt. Nominal keeper-to-inner-plate separation is 0.65 mm. The mounted servo and moving mass change the previous dynamics. No ride or bounce performance is claimed.

Source scripts use adjacent P1, S11 and project V3/V4 assets. Run integrate.py, sweep.py and build.py in the P2 workspace directory with NumPy and manifold3d, then render.py in Blender. The exported plates and Blender file are standalone.
