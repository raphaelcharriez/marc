# Office bench • Plate 00 and S22 head

## [V9.8 first print](../office/Marc-V98-First-Print.zip) · [Five-page guide](../marc/v9.8/bench/Guide.pdf)

Run job 35, Pilot.stl, 33 and 34 in that order for the isolated chassis trial. The six CAD dimensions, PDF layout and kit archive were checked. Confirm office presets and inspect the local slice before printing. Record two unpowered removal cycles. No change to the V9.3 full dry build.


[Stock power review](../marc/stock-power/README.md) · Catalog parts only. V9.6 supplier inquiry retired. No battery purchase or live commissioning yet.

[V9.5 order review](../marc/v9.5/README.md) · [Jobs 30–31 and budget](../office/Marc-V95.zip). Palm Beach Bots approved. Charging equipment is workshop cost. Verify dummy cassette and harness access. Automatic per-cell protection, fuse and total still open.

[V9.4 power supplement](../marc/v9.4/README.md) · [Budget and gauge ZIP](../office/Marc-V94.zip) · [Updated shopping lines](../marc/v9.4/Shopping.csv). Keep V9.3 unpowered. Trial 5 V motor rail supersedes 6 V planning. Check P083/P084 with mock leads. Battery supplier and protection unresolved.

**Current dry-build kit • V9.3**　[Office ZIP](../office/Marc-V93.zip) · [Bench guide](../marc/v9.3/README.md) · [Shopping CSV](../marc/v9.3/Shopping.csv) · [Changelog](../CHANGELOG.md)

Use job 01 first. The 29 numbered jobs replace the older queues for this trial. C018 fit and powered hardware remain on hold. Earlier kits below are historical references.

---

[**Combined office ZIP**](Marc-V84-Office.zip) · [Packing checklist](Visit-Checklist.csv) · [12-page bench manual](Visit-Bench.pdf)

Extract once and open START.html. Follow 00 → 03S → 13S → 14S. Record separate CSVs under the same run ID.

Individual downloads • [Plate 00](Plate00.zip) · [S22](Marc-S22-Office.zip)

Phone target — base Galaxy S22. Use the [S22 head study](../marc/v8/S22/) and its 03S phone gauge, 13S bezel and bridges, and 14S mask. The original V8.4 PDF and phone blank show the S23. The S22 study passed 365 nominal checks and five mesh comparisons. Measure the real island, keys, front lens and plug before committing to head prints. Plate 00 stays first. Interchangeable cradles remain deferred.

On the office laptop with GitHub CLI installed, run once

```sh
gh repo clone raphaelcharriez/marc
cd marc
```

Before each session run `git pull --ff-only` from the checkout. Without Git, [download the five-piece kit](https://raphaelcharriez.github.io/marc/office/Plate00.zip) and extract it.

1. Open [Office00](../marc/v8/V8.4/Office00/) and read [Prompts.md](../marc/v8/V8.4/Office00/Prompts.md). Check the actual printer and material against Settings.csv.
2. Import 00-Fit84-PETG.3mf at 100%. Check five objects against Dimensions.csv, then preview every layer. Skip duplicate STLs.
3. Print [Bench.pdf](../marc/v8/V8.4/Office00/Bench.pdf) for the bench. Test cooled parts, log results in Start.html and export CSV. Browser storage stays on that computer.
   - **623 bearing** — Record the fit and compare free rotation before and after seating. Stop if the bearing binds or the coupon splits.
   - **M3 ring** — Nominal wall is (4.60 − 3.28) / 2 = 0.66 mm. Inspect the sliced wall for gaps. After brim removal, record OD, bore and thickness. Check contact against the actual inner race and clearance to the shield. If the axle stack is available, compare thickness and wheel drag before and after assembly. Record any flare, crushing or rubbing in Notes. Stop on drag or deformation. Leave the assembled check pending if you only have coupons.
4. Save raw logs under private/ at the repository root, which Git ignores. For public results, remove office identifiers, operator and machine details. Save only reviewed data under office/results/ with a unique run name.
5. With write access, use the following example with your actual filename. Review the staged diff before committing.

```sh
git add office/results/run-01.csv
git diff --cached
git commit -m "Record Plate 00 fit measurements"
git push
```

Use this clone on both machines. Changes in other working folders do not sync automatically. Rebuild office/Plate00.zip from the Office00 folder whenever it changes. Keep machine-specific slicer projects private.

Rebuild the individual kits first after source changes, then run python tools/office_kit.py from the repository root with pypdf, Chrome and the lab npm dependencies installed.
