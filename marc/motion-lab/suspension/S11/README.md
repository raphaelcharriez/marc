# Marc S1.1 | Right wheel suspension

The first test checks guide alignment, sag and rebound with the carrier supported. It needs only the four purchases below. The exploded view includes an optional bearing and a servo envelope for orientation. The outer wheel parts and motor are unnecessary for this test. S1.1 hardware and spacers belong together. Keep them separate from the original S1.

![Right-side bench fixture](exploded.png)

## Buy for one module

| Quantity | US listing | Dimensions and listed cost |
|---|---|---|
| 2 | [Lee Spring LCM055D08S](https://www.leespring.com/product/compression-spring-lcm055d08s-stainless-steel) | Stainless, 21 ±0.71 mm free, 7.49 OD, 6.38 ID, 0.56 wire, 3.61 solid, 0.52 ±0.05 N/mm each. Confirm price, minimum order and availability with Lee. |
| 1 pack | [K&S 9822 brass](https://ksmetals.com/products/br45mm-4) | $9.99 for three 300 mm tubes. OD 4, wall 0.45, nominal ID 3.1. Cut two 39.70 mm guides from one tube. |
| 2 | [Bolt Depot 17993](https://boltdepot.com/Product-Details?Category=Machine_screws&Drive_type=Phillips&Drive_type_2=&F_Diameter=3mm&F_Length=50mm&Head_style=Flat&Point_type=&Subcategory=Machine_screws&Units=Metric&Washer_type=) | $0.17 each. M3 × 0.5 × 50 Phillips flat head, zinc steel, 90°, maximum head OD 5.6. |
| 2 | [Bolt Depot 4783](https://boltdepot.com/Product-Details?Category=Nuts&Color=&F_Thread_pitch=0.5mm&Finish=&Material=Steel&Plating=Zinc&Subcategory=Hex_nuts&Thread_density=Coarse&Thread_direction=Right_hand&Units=Metric) | $0.05 each. M3 × 0.5 DIN 934, 5.5 across flats and 2.4 high maximum. |
| Optional 1 | [VXB 1113-5658](https://vxb.com/products/6804-2rs-bearing-20x32x7-sealed-20mm-bore) | $7.77. 6804-2RS, 20 × 32 × 7. Only needed to try the pivot fit. |

Known subtotal $10.43 before springs, shipping, tax, tools and filament. The optional bearing brings that to $18.20 before the same exclusions. Listings do not guarantee checkout inventory. No order placed.

## First print and fit

1. Open 01-Fit.3mf in Bambu Studio. Both plates are generic 3MF geometry in mm. Use 100% scale and select your own printer and material. For a PETG trial start with 0.4 mm nozzle, 0.16 mm layers, four walls. Review small rings and support paths before printing. Orient the coupon with its smallest hole at left. Holes from left to right are 3.30 screw, 4.26 tube socket, 4.32 stop and 4.44 sliding bore. Test with the actual stock. This coupon checks vertical holes. The carrier prints with horizontal bores, which can sag.
2. Pass each screw through a short section of tube before cutting the pair. Nominal diametral clearance is just 0.10 mm. Cut square with a fine saw, deburr inside and out, and check the full length for drag. Match both to 39.70 mm, targeting lengths within 0.05 mm of each other. Reject oval or binding tube. A sliding tube must seat flat without forcing the screw.
3. Open 02-Right.3mf. It includes 14 pieces, with both spring and lockout options. Print one plate. Check the two thin stop sleeves slice continuously. Their wall is 0.69 mm. Inspect countersinks, horizontal holes and the 32.16 mm pocket. Keep the slot elongated. Do not scale the whole assembly to fix a hole.
4. The two guide axes are 45 mm apart. The brass tubes locate in 0.6 mm recesses at each end, leaving 38.5 mm between plates. The countersinks face up and the nut spacers sit outside the bottom plate. Install from above. Each fastener stack is a screw, upper plate, tube through the moving stack, lower plate, printed 2 mm nut spacer and nut. Check for complete nut engagement and flush heads. Snug evenly without crushing the printed seats.
5. First assemble without springs. For each guide fit lock_top (17.6) above the carrier and lock_bottom (3.6) below. The sliding land is 17.3 mm high. Confirm the plates sit parallel with the bearing center 17.5 mm above the bottom plate. Remove the locks and confirm full free movement before adding springs.
6. Support the fixture and capture the top plate while compressing both springs evenly. On each guide fit the 15.4 mm stop inside a spring above the carrier and the 1.4 mm lower ring below. Omit both lock rings. Confirm springs stay seated and the stops contact without rubbing. Use dummy loads only. The brass tubes carry clamp force. Never pull misaligned parts into place with the screws.

## Test

Support the moving carrier, allowing the frame to travel. Center the load over the guides. Record total supported mass including plates and hardware. Under little load the lower rings rest against the lower plate. Approach 360 g gradually and record both sides in bench.csv. Add and remove 50 g at a time. Stop at binding, a hard stop or visible damage. With both springs engaged and neither stop touching, each 50 g should move the plates about 0.47 mm. Check for sticking, unequal compression and residual offset. The unloaded assembly rests against a stop by design.

The 17.6 mm center gap gives 3.4 mm nominal compression per spring and a combined preload of 3.54 N, equivalent to about 360 g per side. The spring gap varies from 15.4 to 19.8 mm, so nominal stroke is ±2.2 mm. Real tolerances shift neutral. At 1.04 N/mm per side this is 2.31 times the original simulated rate. It is a fit and friction test. Do not replay the S1 giggle controller.

## Wheel fit and limits

The optional wheel folder combines V4.1 plates, front core, lid and gauges with V3.2 bridge, tires and rear wheel plus V3.3 pivot coupons, boss and backer. Print 05 separately in TPU. Test the 6804 seat with 00_bores and 00_plugs before fitting it. Place the bearing in the outboard counterbore, then trial-fit keeper_R, boss 11 from outside and backer 12 on the inside. Keep the inner race free. Legacy hardware.csv is reference only. Wheel axle retention, actual hub drilling, keeper screw selection, powertrain and cables remain separate integration work. The spring bench can be tested without them.

The 70 samples in clearance.csv check nominal overlap against fixed CAD at five slide heights and seven rocker angles on both sides, including an estimated plug. The left side mirrors the right assembly. The screw model simplifies head and thread shape. No physical print, slicing, load rating or production fit is verified. The Blender geometry illustrates the bench fixture. Run plates.py and verify.py in the S11 project folder with the existing V3 and V4 CAD sources and manifold3d plus NumPy to reproduce the files.
