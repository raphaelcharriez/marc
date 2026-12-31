from pathlib import Path
s=Path('../v9.1/discover.py').read_text().replace('-.314159 .314159','-.20944 .20944').replace('.285*v','.175*v').replace('*9*wheel_scale','*8*wheel_scale').replace('angle>19','angle>11.8').replace('gap*500','gap*1600').replace('default_rng(910)','default_rng(920)').replace('range(55)','range(65)')
exec(s)
