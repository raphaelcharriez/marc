import csv, statistics as st
from pathlib import Path
from collections import defaultdict
out=Path(__file__).parent
rows=defaultdict(list)
for r in csv.DictReader((out/'runs.csv').open()):
 rows[tuple(r[k] for k in 'design control drag step v w'.split())].append(r)
assert len(rows)==64 and all(len(t)==6 for t in rows.values())
with (out/'summary.csv').open('w') as f:
 w=csv.writer(f);w.writerow('design control drag step target_m_s target_rad_s mean_m_s mean_rad_s min_rad_s max_rad_s'.split())
 for k,t in rows.items():
  ys=[float(i['yaw']) for i in t]
  w.writerow([*k,*[round(x,5) for x in (st.mean(float(i['vx']) for i in t),st.mean(ys),min(ys),max(ys))]])
