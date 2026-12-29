# Office bench • Plate 00

On the office laptop with GitHub CLI installed, run once

```sh
gh repo clone raphaelcharriez/marc
cd marc
```

Before each session run `git pull --ff-only` from the checkout. Without Git, [download the five-piece kit](https://raphaelcharriez.github.io/marc/office/Plate00.zip) and extract it.

1. Open [Office00](../marc/v8/V8.4/Office00/) and read [Prompts.md](../marc/v8/V8.4/Office00/Prompts.md). Check the actual printer and material against Settings.csv.
2. Import 00-Fit84-PETG.3mf at 100%. Check five objects against Dimensions.csv, then preview every layer. Skip duplicate STLs.
3. Print [Bench.pdf](../marc/v8/V8.4/Office00/Bench.pdf) for the bench. Test cooled parts, log results in Start.html and export CSV. Browser storage stays on that computer.
4. Save raw logs under private/ at the repository root, which Git ignores. For public results, remove office identifiers, operator and machine details. Save only reviewed data under office/results/ with a unique run name.
5. With write access, use the following example with your actual filename. Review the staged diff before committing.

```sh
git add office/results/run-01.csv
git diff --cached
git commit -m "Record Plate 00 fit measurements"
git push
```

Use this clone on both machines. Changes in other working folders do not sync automatically. Rebuild office/Plate00.zip from the Office00 folder whenever it changes. Keep machine-specific slicer projects private.
