# Marc • shared project state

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

[**V9.1 Lift off**](marc/v9.1/README.md) · Six virtual discoveries. Start with reduced #196. V8.9 beam contacts lid or tub at ±9° in the mesh sweep. Investigate local relief before widening travel. No hardware release.

[**V9 motion replay**](marc/v9/README.md) · 641 original policies. Wheel commands at 85% add 78 two-surface passes. Prioritize Popcorn and #372 in simulation. Check lug play and tray slip before adding PLA. Historical model only.

[**V8.9 PLA interlock**](marc/v8/V8.9/README.md) · 00E replaces V8.7 hub and disc samples. Fit P14-10 first, inspect flank transfer and measure reversal play. Geometry only. Keep C018 and powered motion on hold pending interface and load tests.

[**V8.8 PLA frame trial**](marc/v8/V8.8/README.md) · Prefer printed ribs and local solid layers over extra metal. Dry-fit 00D instead of both 00C strips. Compare floor flex and slip with a dummy before considering load tests.

[**V8.7 removable cradle and split adapter**](marc/v8/V8.7/README.md) · Optional 00C dry fit after Plate 00. Original tub retained. Check floor grip, horn measurements and 6 mm inward slide with a dummy. P13 and P14 are trial patterns. Keep C018 and powered assembly on hold.

[**V8.6 rocker review and seller questions**](marc/v8/V8.6/README.md) · Hold C018 pending mounted horn dimensions, threads and approved case attachment. The saved V8.5 hollow bar differs from Plate 04. V8.6 restores the keyed print geometry and four clamps. Check 00R patterns and 01/02 seat before structural prints. Fit checks only.

[**V8.5 compact interface trial**](marc/v8/V8.5/README.md) · V8.4/S22 remains the office baseline. Optional Pololu #2595 uses GPIO16 for both directions with GPIO44 free only in this trial. Print 07S for fit checks. Electrical validation pending.

[Expanded first order and GPIO plan](shopping/First-order.md) • One drive sample, SG92R neck and S3-Zero for fit checks. FEETECH C018 selected as rocker target. [Exact C018 listing and CAD results](shopping/Rocker.md) located. Horn and mount fit remain pending. Waveshare board conflicts with the existing adapter bay. Keep it external for bench use only. The office kit alone requires no motor purchase.

**Next session — V8.4 Plate 00.** Extract the [combined office kit](office/Marc-V84-Office.zip) and open START.html. Follow the [packing and printing sequence](office/Visit-Bench.pdf). The optional M2 pilot strip is separate from the four required jobs. The first physical fit results are still unknown. The immediate goal is an easy first assembly with enough clearance for natural movement.

After Plate 00, use the [S22 office kit](office/Marc-S22-Office.zip). Record the bare phone, cable and cooled gauge in the [worksheet](office/S22/Bench.pdf) before 13S and 14S. The five mesh envelopes and offline export were checked. Office profiles, slicing and all physical outcomes remain pending.

## Design decisions

Phone target — base Galaxy S22. Use the [S22 head study](marc/v8/S22/) and its 03S phone gauge, 13S bezel and bridges, and 14S mask. The original V8.4 PDF and phone blank show the S23. The S22 study passed 365 nominal checks and five mesh comparisons. Measure the real island, keys, front lens and plug before committing to head prints. Plate 00 stays first. Interchangeable cradles remain deferred.

| Decision | Why it matters |
|---|---|
| Keep the ivory shell, amber face, mood ears and four conventional wheels | Maintain the original silhouette. No omni wheels, exterior speaker grille or orange side button. The Galaxy S22 handles the face and audio. |
| One driven wheel per side with a single shared rocker | Differential drive plus coordinated pitch for expressive motion. Giggles and bows take priority over balancing upright. Measure scrub on real floors. |
| V8.4 printable spacers, standard neck washer and adjustable ESP32 mount | Reduce sourcing friction and allow fit changes. Use the current 623 interfaces. Keep older 624 and brass hardware out of this build. |
| Prioritize physical iteration over software features | The phone, controller and event-driven server prototypes are separate from validated hardware. Heavy processing belongs off the robot where feasible. |
| $400 robot target, excluding phone and workshop equipment | Check [shopping constraints](shopping/README.md). A priced fit build does not establish the final powered cost. The alternate rocker servo is on hold. |

The early engineering review raised buildability concerns. The V8 simplification proposal led to comparing actuator counts before picking a single rocker. Its earlier budget goals and geometry are historical. [V8 assessment](marc/v8/Marc-V8.html) · [mechanical studies](marc/v8/design/README.md) · [V8.4 caveats](marc/v8/V8.4/README.txt)

## Pre-print review • V8.4 geometry unchanged

Plate 00 remains the next test. [Office checks](office/README.md) cover the thin spacer and bearing. Keep plates 04, 05 and both 08 frames on hold until the actual servo horn pattern, spline, connector exit and power layout are verified. Confirm controller pin allocation and a USB plug path before committing to the shelf. See the [purchase checks](shopping/README.md). No substitute hardware has been qualified.

## Physical validation queue

1. Verify the actual office machine, tool, plate and spool against [Settings.csv](marc/v8/V8.4/Office00/Settings.csv). H3C, 0.4 mm standard flow, textured PEI and PETG HF are starting assumptions. Preview the five objects at full scale.
2. Follow [Bench.pdf](marc/v8/V8.4/Office00/Bench.pdf). Measure the 623 seat, M3 ring, shim pocket and ledge, ESP32 envelope and rocker dummy. Record measured dimensions and fit separately. Leave untested checks pending. Add a reviewed result link here.
3. Correct failed interfaces and reprint affected coupons before plates 01–03. The actuator dummy cannot carry the chassis. Verify the servo spline, voltage and clearance, power protection and harness before powered tests.
4. Collect wheel drag, turn current, loaded pitch, mass distribution and clearances on a guarded fixture. Update simulation inputs and compare against the saved V8.1A baseline before selecting moves for any physical trials.

## Motion and personality

[Experiment guide](experiments/README.md) covers the three-configuration reinforcement learning comparison, single-rocker discovery, selection and interactive generation. The 1.142 kg V8.1A simulated model predates the current CAD. Its 198 replays describe simulated behavior only. Personal preferences and generated descendants live in browser storage. Export before changing laptops.

## Continuity

- **Canonical checkout** — [raphaelcharriez/marc](https://github.com/raphaelcharriez/marc). Pull before a session, then review, commit and push intended changes. GitHub Pages serves main. Private browser state and uncommitted edits stay local.
- **Validated baseline** — The offline handoff check matched 23 geometry archives, 78 STL files, the Plate 00 ZIP and 198 embedded studio policies. Studio rebuild matched the published HTML byte for byte. A clean browser test generated six descendants in two rounds and restored six from export.
- **Coverage** — Current fabrication assets, research data, app source and design history are here. The original conversation, verbatim third-party reviews, signing files, installed environments, older CAD binaries, superseded plate sets and raw local logs are outside the public handoff. Legacy scripts may require their original environment.
- **Update this page** after each milestone. Include the version, evidence link, what changed, open questions and next test. Keep prior detail in Git history.
