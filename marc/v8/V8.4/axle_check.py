from design import *
with open('Axle-check.csv','w') as f:
 w=csv.writer(f);w.writerow(['Side','Wheel','Rotation_deg','Fixed hardware interference mm3'])
 for side in ['L ','R ']:
  for x,n,fix in [(-18,'core',['front_bolt','front_head','front_shim','outer','623 front']),(93,'rear',['bolt93_0','rear_in','rear_mid','rear_out','inner','outer','623 inner','623 outer'])]:
   for angle in range(0,360,15):
    r=g[side+n].translate((-x,0,0)).rotate((0,angle,0)).translate((x,0,0))
    vol=sum(abs((r^g[side+k]).volume()) for k in fix)
    w.writerow([side,n,angle,round(vol,4)])
print('Maximum overlap',max(float(row[-1]) for row in list(csv.reader(open('Axle-check.csv')))[1:]))
