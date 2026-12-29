from spring_bounce import *
p=json.load(open(out/'selection.json'))[1]
with open(out/'sensitivity.csv','w') as f:
 w=csv.writer(f);w.writerow('rate damping freq pass stroke floor pivot end'.split())
 for i in range(-1,9):
  for hz in (3.4,p[0],4.2,4.6):
   q=p.copy();q[0]=hz
   r=episode(model(i),.25,np.zeros(38),custom=wave(q))[1]
   w.writerow([*(rates[i] if i>=0 else (0,0)),hz,r[0],r[10],r[13],r[14],r[5]])
