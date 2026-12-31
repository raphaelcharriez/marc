# Marc V9.2 • Room to rock

[Motion player](https://raphaelcharriez.github.io/marc/marc/v9.2/Lift.html) · [Offline HTML](Lift.html) · [Blender](Marc-V9.2.blend) · [04R beam](04R-Beam-PLA.3mf) · [05R tub](05R-Tub-PLA.3mf)

![Interior with beam in teal and battery in blue](Interior.png)

**Experimental dry-fit branch.** Only the keyed beam and tub changed from V8.9. The beam has shallower shoulders and a relieved underside. Motor and encoder pockets use the convex envelope of five poses with an approximate 0.5 mm allowance. The beam loses 29% of solid volume. Its narrowest relieved shoulder region needs a flex test. No added fasteners. The assembly still uses bought electronics, bearings, wheels and fasteners.

| Target | Result |
|---|---|
| ±12° | No rigid intersections above 0.01 mm³ sampled every 0.5°. First negative interference at −12.5°. |
| ±15° | Lid and tub conflicts remain. |
| ±18° | Also reaches collar and bezel. Defer to preserve silhouette. |

[Pitch sweep](Sweep.csv) records overlaps including intentional wire endpoints. [Yaw check](Yaw.csv) found no head shell to front tire overlap on a 2° grid through ±26° yaw and ±12° pitch about the assumed spindle. Header only means no hits. Neither check guarantees manufacturing clearance.

## Is it easy to assemble?

![Beam insertion with the lid and upper modules omitted](Drop.png)

The existing joint pattern and bolt count are unchanged. [Assembly checks](Assembly.csv) sampled the last 40 mm of vertical insertion every millimeter against selected neighbors. These checks cover the beam and lid individually. Bearing fits, fastener reach with real tools, wiring slack and the completed build remain unverified.

1. Run office Plate 00 and the S22 fit kit first. Check 01/02 key fit, [00R horn pattern](../v8/V8.6/README.md), [00C tray](../v8/V8.7/README.md), [00D frame](../v8/V8.8/README.md) and [00E dogs](../v8/V8.9/README.md). Use a dummy servo and inert pack. Hold C018 until the actual installed horn, fasteners and thread depths are confirmed.
2. Use 04R and 05R together in place of 04 and 05 for this trial only. These are unsliced geometry. Top-level STLs are alternatives. Do not print geometry/. Start with calibrated PLA, 0.4 nozzle, 0.16 layers, five walls, eight skins. Try solid beam and 25% gyroid tub. Orient as supplied. Preview supports under the beam shoulders and tub overhangs. Keep supports clear of sockets, nut seats and bearing bores. Reject warped pads, sag or cracks. No office slice or material tests yet.
3. Support the open tub. With proxy pivots, fit the inner rails, seat the captive nuts and lower the beam. Start all four M3 × 25 bolts before snugging diagonally. Check spacing. Keep right outer rail and cover off for horn access. Tighten beam before adding the head.
4. Fit the lid temporarily. Sweep the disconnected joint by hand first to ±8°, then ±10°, then toward ±12° only if free. Record first rub, play and beam flex in each direction. Check the motor plugs and remove support residue. Stop for binding. Repeat after routing leads and adding the unpowered head. Check floor gap with a supported fixture. No powered motion approval.

## Movement discovery

[Moves](Moves.csv) · [Floor distances](Floor.csv) · [Soft bob reduced](Soft.csv)

4,160 MAP-Elites trials produced 172 retained policies. 153 stayed within 12° on both surfaces. Ten met the tighter 11.8° and >1 mm sampled floor margin on both surfaces. This geometric filter ignores current and torque limits. It uses the historical MuJoCo model, with the joint soft limit set to 12°, pitch command gain 0.175 rad and wheel gain 8. The old S23 mass allowance remains. CAD vertices were transformed after replay. The physics solver could not react to body strikes. Floor checks cover the beam, tub, frame, two rails, lid and three head shells. Fasteners, cables and other components remain outside this check.

* Start with Soft bob #50 at 85% wheel commands. The worst of two simulated peaks was 0.236 N·m. Selected floor margin was 1.91 mm. This only informs bench planning.
* Kick up #46 and Giggle fit #20 reached the 0.48 N·m simulation cap and exceeded the earlier drive current screen. They are virtual targets. Floor strike #83 illustrates why wheel height alone is misleading. Its lid passes 4.51 mm through the simulated floor.
* The player uses illustrative geometry. The reduced #50 rows are appended to the original 344 evaluations.

Rebuild from this folder. Generate ../v9.1/neutral.npz via its Blender extract.py. With V8.4 on PYTHONPATH and the CAD environment run build.py, plates.py and yaw.py. Run scene.py with V8.9 open in Blender and verify.py separately. In the MuJoCo environment run learn.py, floor.py, floor.py --slow, shortlist.py and player.py. Run node check.cjs for the local WebGL smoke test.
