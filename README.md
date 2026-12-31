# Marc   /   V9.3

## [V9.8 first print](office/Marc-V98-First-Print.zip) · [Five-page guide](marc/v9.8/bench/Guide.pdf)

Run job 35, Pilot.stl, 33 and 34 in that order for the isolated chassis trial. The six CAD dimensions, PDF layout and kit archive were checked. Confirm office presets and inspect the local slice before printing. Record two unpowered removal cycles. No change to the V9.3 full dry build.


[V9.8 harness trial](marc/v9.8/README.md) · [Office kit](office/Marc-V98.zip)

Power gauges and revised leads clear 49 rocker samples. Check actual parts against job 35 before tub 34. Carrier, strain relief and checkout total remain open. Keep V9.3 dry baseline unchanged.

[V9.7 stock battery fit](marc/v9.7/README.md)

Revised tub and removable saddle clear 49 sampled rocker positions. Trial PLA jobs 33 and 32 with a dummy. V9.3 dry baseline unchanged. Check cable exit, protection and office stock before ordering. The $400 cap remains conditional.

[Stock power review](marc/stock-power/README.md) · Catalog parts only. V9.6 supplier inquiry retired. No battery purchase or live commissioning yet.

[V9.5 order review](marc/v9.5/README.md) · [Jobs 30–31 and budget](office/Marc-V95.zip). Palm Beach Bots approved. Charging equipment is workshop cost. Verify dummy cassette and harness access. Automatic per-cell protection, fuse and total still open.

[V9.4 power supplement](marc/v9.4/README.md) · [Budget and gauge ZIP](office/Marc-V94.zip) · [Updated shopping lines](marc/v9.4/Shopping.csv). Keep V9.3 unpowered. Trial 5 V motor rail supersedes 6 V planning. Check P083/P084 with mock leads. Battery supplier and protection unresolved.

**Current dry-build kit • V9.3**　[Office ZIP](office/Marc-V93.zip) · [Bench guide](marc/v9.3/README.md) · [Shopping CSV](marc/v9.3/Shopping.csv) · [Changelog](CHANGELOG.md)

Use job 01 first. The 29 numbered jobs replace the older queues for this trial. C018 fit and powered hardware remain on hold. Earlier kits below are historical references.

---

[Changelog](CHANGELOG.md) · [V9.2 interior and assembly](marc/v9.2/README.md) · Experimental 04R/05R pair. Check beam flex and lid clearance unpowered. V8.4/S22 remains the office baseline. Soft bob #50 at 85% wheel command is the next simulation candidate.

[**V8.5 compact interface trial**](marc/v8/V8.5/README.md) · V8.4/S22 remains the office baseline. Optional Pololu #2595 uses GPIO16 for both directions with GPIO44 free only in this trial. Print 07S for fit checks. Electrical validation pending.

[**Combined office ZIP**](office/Marc-V84-Office.zip) · [Packing checklist](office/Visit-Checklist.csv) · [12-page bench manual](office/Visit-Bench.pdf)

Extract once and open START.html. Follow 00 → 03S → 13S → 14S. Record separate CSVs under the same run ID.

Individual downloads • [Plate 00](office/Plate00.zip) · [S22](office/Marc-S22-Office.zip)

**A companion robot with four wheels, one rocker and a Galaxy S22 for a face.**

[**Current state and next test**](PROJECT.md) · [Visit the project](https://raphaelcharriez.github.io/marc/) · [Print at the office](office/) · [Shop parts](shopping/) · [Explore motion](experiments/)

![Marc exploded into modules](marc/v8/V8.4/Modules.png)

## Start with the fit tests

[Download Plate 00](https://raphaelcharriez.github.io/marc/office/Plate00.zip) or clone the whole project. Open the extracted Start.html offline. The first five pieces test interfaces before a full build. All plates are geometry only. Confirm machine, spool and slice in Bambu Studio.

| Workbench | Files |
|---|---|
| Current build | [V8.4](marc/v8/V8.4/) · [assembly PDF](marc/v8/V8.4/Assembly.pdf) · [S22 head guide](marc/v8/S22/) · [Blender](marc/v8/S22/Marc-S22.blend) |
| Fabrication | [23 plates](marc/v8/V8.4/plates/) · [78 STL exports](marc/v8/V8.4/STL/) · [material and slice notes](marc/v8/V8.4/PlateManifest.csv) |
| Electronics | [loom](marc/v8/V8.4/Loom.csv) · [routing](marc/v8/V8.4/Routes.png) · [hardware](marc/v8/V8.4/Hardware.csv) |
| Engineering | [V8 calculations](marc/v8/) · [axle checks](marc/v8/V8.4/Axle-check.csv) · [crossmember study](marc/v8/V8.1A.3/Study.md) |
| Behaviour | [phone and server prototypes](marc/v6.1/) · [touch and social reactions](marc/v4/personality/) · [personality studio](marc/v8/lab/wild/personality/) |

**Fit prototype.** The rocker gauge cannot support loads. Powered operation, battery protection, servo compatibility and actual motion remain unverified. Never send simulated policies directly to hardware.

## History

[First concept](marc/v1/) → [wheel design](marc/v2/) → [chassis](marc/v3/) → [expressions](marc/v4/) → [Android](marc/v5/) → [event processing](marc/v6/) → [packaging](marc/v7.5/) → [single rocker](marc/v8/).

Earlier folders preserve design studies, simulation outputs and source for reference. Use V8.4 for printing. Historical instructions may reference omitted archives, older fabrication exports, local dependencies or signed apps. No signing credentials or installed environments are distributed.
