import csv
from pathlib import Path
import numpy as np
s=Path('../../v7.5/mass.py').read_text()
exec(s[s.index('def geom'):s.index('root=Path')])
exec(s[s.index('def printmass'):s.index('proxy=')])
rows=[]
def add(n,m,x,y,z,src):rows.append([n,round(m,3),x,y,z,src])
for row in csv.DictReader(open('../../v7.5/analysis/components.csv')):
 n=row['item']
 if n.startswith(('R ','L ')):
  if n[2:].startswith(('bolt5','guide','lower','nut5','spacer','spring','stop')) or n.startswith(('L ST','L case','L horn')):continue
 elif not n.startswith(('20_','21_','22_','23_','27_','28_','29_','6805','BackScrew','Bridge','Ear','PortPlug','S23','Shoe','Tongue','shim','Phone pads')):continue
 add(n,*[float(row[k]) for k in ['grams','x_mm','y_mm','z_mm']],'V7.5 carry-over')
for p in sorted(Path('concept').glob('*.stl')):
 if p.stem.startswith(('Pack','IMU','Driver','Feather','Bus','Drive ')):continue
 v,a,c=geom(p);add(p.stem,v*.0027 if p.stem=='Tie' else printmass(v,a),*c,'Al tube' if p.stem=='Tie' else 'polymer proxy')
for n,m,x,y,z in [('Pack',59,40,-27,-7.5),('Neck',14,-2,0,55),('Harness + LEDs',35,22,0,25),('Hardware allowance',25,14,0,15),('Drive BEC',21,86,-24,0),('Adapter',13,86,18,0),('Controller group',11,23,0,16),('Protection',37,50,0,6),('Pitch regulation',35,65,0,17),('Logic supply',20,64,0,16)]:add(n,m,x,y,z,'allowance')
with open('mass-study.csv','w') as f:
 w=csv.writer(f);w.writerow(['item','grams','x','y','z','basis']);w.writerows(rows)
mass=sum(r[1] for r in rows);cg=sum(r[1]*np.array(r[2:5]) for r in rows)/mass
print(mass,cg,1-(cg[0]+18)/111)
