# Movement lab

- [Compare three chassis](https://raphaelcharriez.github.io/marc/marc/v8/lab/Marc-Moves.html) · [training protocol](../marc/v8/lab/README.md)
- [Replay 198 candidates](https://raphaelcharriez.github.io/marc/marc/v8/lab/wild/Marc-Wild.html) · [MAP-Elites search and assumptions](../marc/v8/lab/wild/README.md)
- [Rate movements in the studio](https://raphaelcharriez.github.io/marc/marc/v8/lab/wild/personality/Marc-Personality.html) · [source](../marc/v8/lab/wild/personality/)
- [Earlier suspension and spring experiments](../marc/motion-lab/) · [touch demo](https://raphaelcharriez.github.io/marc/marc/v4/personality/Marc-Touch.html)

Use a WebGL2 browser. Export your ratings before switching laptops. Motion clips are simulations of earlier models. The V8.1A search used ideal joints and approximate contact, with no measured motor temperature or actual wiring drag.

## How a movement gets selected

| Stage | Implementation | Output |
|---|---|---|
| Compare 0, 1 and 2 rockers | [Episodic policy gradient](../marc/v8/lab/learn.py) · [evaluation](../marc/v8/lab/evaluate.py) | [Task scores](../marc/v8/lab/results.csv) and saved policy NPZ files |
| Discover single-rocker moves | [MAP-Elites](../marc/v8/lab/wild/search.py) · [physics](../marc/v8/lab/wild/physics.py) | 80 batches of 64, seed 804. The [bank](../marc/v8/lab/wild/bank.npz) retains 641 policies. |
| Screen on two surfaces | [Retest](../marc/v8/lab/wild/retest.py) · [results](../marc/v8/lab/wild/archive.csv) · [selection](../marc/v8/lab/wild/pack.py) | 198 pass both. The first six featured IDs are 568, 529, 633, 538, 599 and 52. The rest follow archive order. |
| Learn from votes | [Controls](../marc/v8/lab/wild/personality/learning.js) · [candidate generator](../marc/v8/lab/wild/personality/evolve.js) | Love scores 1, Funny 0.55 and Pass −1. Loved moves supply parents, with Funny as fallback. Test 72 variations and keep up to three distinct matches passing both screens. |

The six entries in policies.json are parity test fixtures. The complete studio embeds 198 policies from bank.npz. Rating-driven evolution is separate from the original reinforcement learning comparison. Emotion labels and eye colors do not retrain the physics.

## Transfer a personal library

Select **Export library** in the source browser. Transfer Marc-V81A-ratings.json privately. Back up the receiving browser first, then choose **Import** there. Review the confirmation because matching entries can be replaced. Check your favorites and generated move count. Git ignores the default export name. Do not publish personal notes.

## Rebuild and test from the repository root

The standalone HTML works without installing dependencies. For development use Python 3.12, Node/npm and Chrome. Run these commands in a dedicated Python environment.

```sh
python -m pip install -r lab/requirements.txt
npm ci --prefix lab
npm ci --prefix marc/v8/lab/wild/personality/engine
cd marc/v8/lab/wild/personality
python build.py
node parity.mjs
node learn-test.cjs
cd ../../../../..
python tools/check_handoff.py
```

The build uses the existing archive. Changing training scripts can overwrite expensive outputs. Preserve a baseline and record model, seed, parameters and comparative results before promoting a new set. Use build.py for the current studio. integrate.py is a historical template migration.
