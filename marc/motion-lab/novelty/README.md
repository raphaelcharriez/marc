# Marc • Open-ended motion search

[Watch four stock replays](Marc-novelty.mp4) · [All 800 transfer tests](transfer.csv) · [Archived controllers](archive.json)

Each trial starts from rest. The camera follows 84% of the chassis translation over a 50 mm grid. The head stays fixed to the body. All four use the original pivot, battery placement and rear friction coefficient 0.25. The design column shows where the movement was discovered.

| Start | Clip | Discovery design | Stock replay at nominal settings |
|---|---|---|---|
| 0 s | 83 Whiplash | Pivot forward 4 mm | 103.7° heading span and 9.6 mm peak wheel gap |
| 3.2 s | 91 Boomerang | Pivot aft 4 mm, battery aft 6 mm, grip 0.40 | 123.6 mm out, finishes 24.7 mm away and rotated 33.6° |
| 6.4 s | 133 Getaway | Battery aft 6 mm | Finishes 146 mm away with 124 mm lateral displacement in the starting frame |
| 9.6 s | 155 Shimmy | Pivot aft 4 mm, battery forward 6 mm, grip 0.15 | 40.9° heading span and 9.1 mm peak gap, ends 4.9 mm from start with 17.7° heading change |

## How discovery worked

Twenty generations of 54 trials explored 27 designs. Each policy interpolates nine values for each of drive, turn, synchronized tilt and differential tilt plus two velocity feedback gains. The envelope tapers to zero. New candidates mutate archived controllers, sometimes changing design, with fresh random candidates mixed in.

Each rollout produces 20 samples of heading, pitch, horizontal position and diagonal wheel gap imbalance. The score is mean Euclidean distance to the eight nearest other trajectories in the batch and archive after scaling these quantities. Eight high-scoring candidates join the archive per generation. This is evolutionary novelty search with no choreography targets. Similar motions and mirror images can occupy multiple entries.

630 of 1,080 trials passed the exploratory filters. These require excursion under 155 mm, pitch between −9° and +5°, wheel gap under 14 mm and modeled peak rocker torque below 0.42 Nm. These thresholds were chosen for simulation. They do not establish physical clearance or actuator suitability.

111 of 160 archived candidates passed all five stock tests. Cases 0–4 use (rear grip multiplier, volts, delay ms) of (1,5,20), (0.83,4.8,40), (1.17,5.1,0), (0.97,4.9,0), (1.08,5,40). RMS is the normalized trajectory difference from discovery. A pass checks the filters only. The film selections emphasize turn span, excursion and return, lateral travel, and small final displacement. Each was chosen after reviewing the tests.

The model lacks internal collision, wire routing, measured tire friction, servo speed limits and thermal behavior. Keep these moves in simulation. Compare real tire slip and loaded rocker tracking before motor playback.

## Reproduce

From marc/motion-lab run novelty.py, replay_novelty.py and novelty_film.py in order with ../../lab/.venv/bin/python. Run Blender against ../v4/mechanical/Marc-4.1.blend with -P novelty/render.py and encode novelty/frames at 25 fps. Archive rows contain design index, policy, normalized samples and metrics. Design numbering follows evolve.py. Distances are in mm and headings in degrees.
