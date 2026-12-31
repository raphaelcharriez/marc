# Working on Marc

Read [PROJECT.md](PROJECT.md) first. Check git status and recent history before editing. Keep the user's local changes. Work in this repository on both laptops. The old Robotic/marc folder is a historical snapshot.

- Use marc/v10 for the two-phase office handoff, retain marc/v8/V8.4 as historical geometry and marc/v8/lab for the motion search. Older versions are evidence, not current specifications. Keep render, simulation, measured result and proposed change distinct.
- Record new decisions, evidence, unresolved issues and the next concrete test in PROJECT.md before handing off. Link to the changed files. Never infer a physical pass from simulation.
- When changing the studio, edit templates and source, then rebuild per experiments/README.md. For changes to Plate 00 regenerate the matching office/Plate00.zip. Run python tools/check_handoff.py after either change. Explain any changed baseline in the same commit.
- Keep raw measurements, private review text, personal ratings, credentials and machine profiles out of this public repository. Review staged files and embedded local paths before publishing. Report what was tested and whether changes reached GitHub.

- Update CHANGELOG.md with every project change in the same commit. Link the affected files, summarize tests and remaining limits, and identify any change to the office build baseline.
