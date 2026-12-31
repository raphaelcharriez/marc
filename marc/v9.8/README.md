# V9.8 • Power harness dry fit

## [V9.8 first print](../../office/archive/Marc-V98-First-Print.zip) · [Five-page guide](../../marc/v9.8/bench/Guide.pdf)

Run job 35, Pilot.stl, 33 and 34 in that order for the isolated chassis trial. The six CAD dimensions, PDF layout and kit archive were checked. Confirm office presets and inspect the local slice before printing. Record two unpowered removal cycles. No change to the V9.3 full dry build.


[Office kit](../../office/archive/Marc-V98.zip) · [Blender](Marc-V9.8.blend) · [Worksheet](Order.csv) · [Route dimensions](Routes.csv)

![Tray with pack and saddle hidden](Routes.png)

Purple marks the connector pair, gold the fuse assembly, blue the switch and green the existing regulator reserve. Red and black show proposed supply and return paths. Only the main feed through the regulator input area is represented. These are solid space gauges, not detailed vendor models or functional mounts.

![Installed pack gauge](Power.png)

## Check before committing a full print

* Compare the mated KBT plug, insulation and cable relief with the 14 × 48 × 14 mm purple block. [Tensility 50-00616](https://www.tensility.com/products/50-00616) is a 17.6 mm molding jack rated 7.5 A, 5.5 × 2.1 mm. It needs termination and strain relief. Verify usable insertion and contact with the actual plug. The pack lead exit and 17.7 mm exposed path are assumptions. No extra lead storage is modeled. Leave the battery intact.
* The [0FHM0001XP drawing](https://media.digikey.com/pdf/Data%20Sheets/Littelfuse%20PDFs/0FHM000x_MINI_Blade_Fuse_Holder.pdf) gives 56 ±1.5 mm before leads. Trial [Keystone 3568](https://www.digikey.com/en/products/detail/keystone-electronics/3568/2137306) instead. Its [16 × 6.73 mm body footprint](https://static.mercateo.com/e5/0ba581d7d9db4b0489666a9ef094c411/pdf/1769541.pdf?v=15#page=46) sits within a proposed 17 × 20 × 22 mm assembly including fuse, through-hole carrier and insulation. The board has yet to be designed. Check underside pin space, pull clearance and terminals.
* [FingerTech Mini](https://www.fingertechrobotics.com/proddetail.php?prod=ft-mini-switch-metric) has a 12.7 × 12.7 × 6.35 mm body with 6.35 mm tab extensions. Check the actual variant, screw axis, head travel and tabs within 15 × 22 × 14 mm. The proposed underside opening is 7.6 mm. Verify the switch can be secured and reached without tipping a running robot.

## Office sequence • no cells or power

1. Import 35-Gauges-PLA.3mf as geometry at 100% on the actual Bambu profile. Start at 0.20 mm layers with a 0.4 mm nozzle. Compare the three labeled objects against Print.csv. Mark the blocks before removing them. If the actual parts exceed a block, stop before 34.
2. Reuse V9.7 job 33 for saddle and dummy. Job 34 replaces 32 for this experiment only. Preview the underside, narrow passages and bridges in the slicer. Avoid trapped supports. Check the three pads and clear the passages after printing.
3. With upper assembly and servo tray off, thread loose mock cords through the divider before fitting blocks. Follow Routes.png. Use 2.5 mm OD for individual paths and 4 mm for the pack tail. Routes.csv gives centerlines, not wire cut lengths. Check free bends and spare lead storage with realistic insulation. The 11.5 mm input stub and tight return bend are especially uncertain.
4. Locate the blocks on the pads with temporary removable tape. Align the blue block over the underside hole. Check straight tool access with a blunt probe. Fit the rocker hardware, then the dummy and saddle per the V9.7 procedure. Park loose leads before lifting the dummy. Check shelf and lid closure without force.
5. Move by hand from neutral toward each limit. Stop on contact. Record measured dimensions, minimum clearance, rubbing, tool reach and removal order in a local copy of Test.csv. Reject any pinching or loose block. No powered tests.

## Evidence and cost

[Checks](checks.txt) include intended wire endpoints, bus contact and screw pilots. [Sweep](Sweep.csv) reports overlaps above 0.01 mm³ against fixed gear at 49 half-degree samples through ±12° at neutral yaw. Header only means none found. Initial lead paths hit the motor plugs and were moved inward. The 7.2 mm access probe clears at neutral. Pack lift assumes the power lead disconnected and parked. No dynamic flex, strain relief, physical access or electrical validation.

At [NYC example tax](https://portal.311.nyc.gov/article/?kanumber=KA-01675), $380.12 becomes $413.86. Reusing office M3 × 14, 22 and 40 screws plus both wire lines gives $350.74 or $381.87 taxed. That leaves $16.65 pretax for all open lines including shipping and estimate overruns. Includes $2 holder and $5 board allowances. Confirm every blank and actual stock before purchase. Owned phone and workshop tools excluded.

Hold electrical orders. Confirm KBT protection thresholds, polarity, plug and jack limits, servo peak current, switch DC rating, branch wiring and fuse coordination. A 7.5 A fuse marking alone cannot establish protection for a 7.5 A jack. The raw servo branch, secure retention, carrier, terminal insulation and regulator wiring remain open.

Rebuild with V9.7 dependencies and PYTHONPATH=../v9.7:../v9.2:../v8/V8.4. Run python build.py > checks.txt, python plates.py and python cost.py. Run scene.py in Blender against the V9.2 master.
