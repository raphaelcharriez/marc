# Marc S1 • Concealed suspension fit prototype

Start with one unpowered right module. The bench pieces replace the two large chassis plates for this test. The spring seats sit immediately inboard of the rocker cover. The bearing, keeper, servo and wheel bar move vertically together. The wheel bar can still rotate about the bearing. The exterior cover, cowl, wheel spacing and head are unchanged. The revised underside has relief openings and recessed top fasteners. This is a printable fit study. No physical tests or spring sourcing have been completed.

![Exploded right fixture](exploded.png)

## Print one side first

All STLs are in mm and oriented for the bed. Use the kit folder. For a first PETG trial try a 0.4 mm nozzle, 0.20 mm layers and four walls. Preview the thin sections, horizontal guide holes, bridges and countersinks in the slicer. Keep support out of sliding surfaces where possible. Clear the bores and measure them before assembly. Use a fine layer height for the thin keeper. The two mirrored carriers and keepers are handed. Verify the large bearing counterbore faces outboard. The original parts are untouched.

| Mode | Print once | Print twice per right fixture |
|---|---|---|
| Shared | carrier_R, bench_top, bench_bottom, keeper_R | — |
| Locked at neutral | — | lock_top, lock_bottom |
| First spring fit, ±3 mm | — | stop_short_travel, shim_short_travel |
| Full study, ±3.6 mm | — | stop |

Use one mode at a time. For a full robot replace bench_top and bench_bottom with one deck and one rail shared by both sides. Add carrier_L and keeper_L. Double the two-per-side parts and hardware. The full plates replace V4.1 parts 14 and 15. The deck assumes both electronics boards move up 2.3 mm, with only 0.2 mm left on their original standoff faces. Check insulation, solder joints, plugs and screw lengths before fitting real electronics. Verify the revised rail around the harness and bearing openings.

## Hardware targets for one side

| Qty | Item | Target dimensions or fit |
|---|---|---|
| 2 | Smooth metal guide tubes | Ø4 outside, Ø2.6 inside, 38.5 long, square ends |
| 2 | Flat-head through screws and nuts | M2.5, 90° head up to Ø5.3, 48 overall modeled, nut envelope Ø5.96 × 2.1. Trim longer stock to fit and check thread engagement. |
| 2 | Matched compression springs | 0.225 N/mm each, OD ≤8.7, ID ≥6.5, solid height below 12 mm, seated ends |
| 1 | Existing bearing | 6804, 20 × 32 × 7 |
| 1 set | Existing carrier hardware | ST3215 envelope, horn, keeper and servo mounting screws for later fit checks |

These are design targets. The gold coils are illustrative. The collision study uses annular envelopes. No vendor part or price is assumed. Two parallel springs give 0.45 N/mm per side. The neutral seat gap is 16.5 mm. For the earlier simulated sprung mass of 780.9 g, each spring would need 1.92 N preload, or approximately 25.0 mm free length. This design moves the servos with the rockers. Removing the simulated 110 g servo pair from the supported mass alone changes that estimate to 23.8 mm. Weigh the actual suspended assembly and account for unequal loading. For equal loading use free length in mm = 16.5 + supported mass in kg × 9.81 / (4 × 0.225). Check for coil bind and bowing throughout travel.

## Bench procedure

1. Place the carrier with the bearing opening facing you. The guides are 45 mm apart, at X 5 and 50. The round Ø4.44 bore locates the carrier. The second bore has 0.6 mm additional fore-aft length for alignment tolerance.
2. Start with no bearing, servo or springs. Slide both tubes through the carrier. Check smooth parallel motion by hand. The tubes act as spacers between the top and bottom plates. The screw heads sit in the countersinks above the top plate and nuts below the lower plate.
3. Establish neutral using a 16.5 mm lock_top above each sliding land and a 3.6 mm lock_bottom beneath. The movable land is 18.4 mm high. The complete stack should equal 38.5 mm. Confirm the bearing axis is 17.5 mm above the lower plate's upper face. Check both guides remain parallel.
4. For the short test remove the lock pieces. Fit each 0.6 mm shim below its sliding land. Above each land slide the 13.5 mm stop inside the spring over the guide. Seat the coils between the land and top plate. Capture the spring pair with a clamp while installing the screws. Check the stops touch before the coils bind. For the ±3.6 mm version omit the lower shim and use the 12.9 mm stop.
5. Support the carrier and progressively load the plates with dummy mass. Measure sag at each end, breakaway friction and rebound. A 100 g added load on one isolated module predicts 2.18 mm extra deflection if travel permits. Record both loading and unloading in bench.csv. Stop when either stop contacts or the carrier sticks.
6. Trial-fit the bearing, keeper, servo, rocker and actual leads. Check the thin bearing crown (about 0.92 mm radial material), keeper holes and lower rail stiffness. Check both tilt directions at both stroke ends. The original servo mount and cable exit are approximate. Keep all tests unpowered until alignment, strength and wire slack are established.

## What was checked

All 13 STL designs reimport as single closed manifold solids. The first slide design had four interference cases in 70 samples. The final design shows zero modeled intersections above 0.002 mm³ in the same 70 combinations including the estimated encoder plug. The sweep samples both sides by mirroring the right wheel assembly against the actual asymmetric board positions, five slide positions from −3.6 to +3.6 mm and seven rocker angles from −8° to +4° in 2° steps. Positive slide means wheels rise relative to the deck. Positive angle corresponds to nose-down with wheels level. The bench plates were separately checked at center and both ends at zero tilt.

This checks nominal overlap at sampled poses. It cannot establish tolerance margins, all intermediate positions, cable bend radius, fastener retention, bending strength or fatigue. The CAD does not predict a repeat of the previous 6.6 mm simulated bounce. The short stops limit total travel to 6 mm, and the moving mass changed. Do not run the previous giggle controller on the prototype.

In the original project run export.py then verify.py from marc/motion-lab/suspension using NumPy and manifold3d. The source references the neighboring V3 and V4.1 CAD. The Blender file contains the assembled right fixture. The exploded rendering separates parts for visibility.
