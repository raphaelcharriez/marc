import csv,math
r=list(csv.DictReader(open('analysis/components.csv')))
def evaluate(scale=1,k=.516,free=21,t=0):
 def mass(a):return float(a['grams'])*(scale if a['group']=='Print' else 1)
 M=sum(map(mass,r));S=sum(mass(a)*int(a['sprung']) for a in r)
 x,y,z=[sum(mass(a)*float(a[q+'_mm']) for a in r)/M for q in 'xyz']
 force=S*9.80665/4000
 dz=force/k-(free-17.6)-t
 return [round(i,4) for i in [scale,k,free,t,M,S,x,y,z+34,(93-x)/111*100,force,dz,2.2-dz,2.2+dz,z+34-S/M*max(-2.2,min(2.2,dz)),math.sqrt(k*4000000/S)/(2*math.pi)]]
with open('analysis/spring.csv','w') as f:
 w=csv.writer(f);w.writerow('print_scale k_N_mm free_mm shim_mm total_g sprung_g x_mm y_mm neutral_height_mm front_pct N_each sag_mm bump_mm droop_mm loaded_height_mm undamped_Hz'.split())
 for scale in [1,.8,1.2]:
  for k,l in [(.516,21),(.466,20.29),(.566,21.71)]:
   for t in [0,.4,.8,1.2,1.6]:w.writerow(evaluate(scale,k,l,t))
for sh in [0,1.2,1.6]: print(evaluate(t=sh))
print('mass at stops',4*.516*5.6/9.80665)
