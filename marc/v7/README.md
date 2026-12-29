# Marc V7 • first packaging study

Open Marc-V7.blend in Blender. The file is self-contained and uses millimeters. Use the Outliner to toggle the head, phone, neck, body, electronics and the three collections on each side. Marc.png uses the saved camera. Ivory.png shows the opposite cheek under warmer light. Profile shows the S23 service opening. Inside and UnderDeck hide components for inspection. Layers spreads the groups apart for orientation only.

## Geometry

* The V4.1 phone head, illuminated ear forms, neck, cowl and battery cassette retain their original coordinates. The eyes represent pixels on the S23. Blue represents reserved volume for a 65 × 32 × 25 mm pack. No specific pack has been qualified.
* Both wheel pods use the P2 arm and sliding carrier. The left is a geometric reflection. Check handed connector exits, horn indexing, actual fastening access and wire routing on a physical mock-up before releasing a left print.
* +X is rearward. Front and rear axle centers at −18 and +93 give 111 mm spacing. Wheels are 68 mm in diameter on a 168 mm track. The neutral CAD envelope is about 179 × 212 × 197 mm including ears.
* Mirrored bench tops would overlap by 36 mm across the center. The shared S1.1 deck and rails replace both bench fixtures. The guide centers are X 5 and 50 at Y ±61.25. Do not transfer the bench fastener stack without checking the thinner deck and bolt protrusion.
* Smooth covers remain cosmetic. Resolve retention and screw clearance before driving. The battery bus, regulators, onboard servo interface, charging hardware, cable strain relief and service access remain open.

## Verification

poses.csv contains 65 samples per side at five vertical positions from −2.2 to +2.2 mm and integer rocker angles from −8° to +4°. A blank overlaps column means no flagged intersection of moving arm or slider geometry against the fixed chassis and suspension hardware. The guide springs use annular envelopes. The test also checks fixed parts against one another and guide hardware against the body. It uses a 0.001 mm bounding-box filter and 0.002 mm³ intersection threshold. Separate P2 tests cover internal arm-to-slider fit. Opposing wheel assemblies stay on separate sides of the center plane.

This is a static layout study. It does not establish tolerances, cable motion, dynamic stability, spring preload under actual mass, floor contact during rocking or safe operation. First validate the right P2 bench module, then check a mirrored mock-up against a real servo and validate the shared frame with inert weights.

## Regenerate in the project workspace

Run fit.py from marc/motion-lab/suspension/P2 with NumPy and manifold3d. Check stdout for static intersections and inspect poses.csv. Run Blender in background with build.py from marc/v7, then open Marc-V7.blend in background with extra.py for the additional views. Source scripts depend on the adjacent project revisions.
