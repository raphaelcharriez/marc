# Marc V8.1A.3 | Ribbed rocker

Open Start.html offline. These files supersede the earlier manual fixture. The four M3 × 25 bolts and nut pockets stay in place. Dry fit the two new coupons before either rail. Confirm the key shoulders seat, both ribs clear the cheeks and the thin walls between bolt holes and slot remain intact. Use the same profiles intended for the finished pieces. The 3MF files contain geometry only.

## Peak twist at 0.36453 N·m

| Variant | Degrees |
|---|---:|
| Previous geometry and six skins | 0.380 |
| Previous geometry and twelve skins | 0.342 |
| Add only outboard ribs to twelve skins | 0.299 |
| Change only the key to 10 mm wide and 11.15 mm proud with twelve skins | 0.237 |
| Both changes with 17 mm center | 0.229 |
| Both changes with 18 mm center | 0.211 |
| Final geometry with softer properties | 0.458 |

The 18 mm center gives extra margin. Each flared shoulder joins two 3 mm ribs that straddle the 24 mm seat. Width reaches 31 mm locally. Solid envelope volume rises from 49.85 to 57.23 cm³, or 60.8 to 69.8 g at assumed density 1.22 g/cm³. Compare slicer masses with matching profiles. The enlarged envelope was checked on the bench fixture only.

## Assumptions and checks

The linear Saint-Venant section solver integrates twist between bolt rows under the entire recorded actuator torque. It approximates each half as 55.8 mm of uniform center (ignoring flare benefit), 4.7 mm of dense end and 1.7 mm with full hole chords removed. Five 0.42 mm walls, twelve 0.16 mm skins each face. Assumed shear modulus 900 MPa and equivalent core stiffness 25% of shell for the middle case, 450 MPa and 10% for soft. These are sensitivity assumptions, not measured filament properties. A 45% gyroid does not guarantee those ratios. Changing mesh pitch from 0.25 to 0.20 mm shifts final twist to 0.214°. Motion rows use the finest available mesh per case. The 396 saved torque cases are reused without rerunning dynamics for changed mass.

Short end warping, notch stress, interlayer failure, creep, vibration, joint play and bolt preload are unresolved. A separate instrumented fixture must isolate beam rotation from rail and joint rotation. A 111 mm pointer moves 0.484 mm at 0.25°. Zero unloaded, compare both directions under calibrated torque and recheck after unloading. Stop on slip, cracks or permanent set. No powered clearance or load rating is implied.

Run python simulate.py with NumPy to refresh the comparison and motions tables. Run python check.py then python plates.py with NumPy and manifold3d to regenerate meshes and verify fixture fit. Start with the assembly unloaded. The Blender scene shows the optional servo configuration.
