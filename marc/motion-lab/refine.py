from sweep import *
rails=fixed['15_rails']
for k in [-1,1]:
 rails-=M.batch_hull([C(x,k*y,3,-24,-16) for x in [-22,-9] for y in [31,70]])
printfile('15_relief',rails)
deck=fixed['14_deck']
for k in [-1,1]:deck-=B(-25,k*33,23,27,18,20)
printfile('14_low_profile',deck,True)
fixed['14_deck']=deck
fixed['15_rails']=rails
for n in ('DRV','IMU'):fixed[n]=fixed[n].translate((0,0,1.5))
for a in [0,-12,-14,-16,-18,6.5,7.5,8.5]:print(scan(a))
print('before after rails cc',scene['15_rails'].volume()/1000,rails.volume()/1000)
print('boards to deck',[(n,(fixed[n]^deck).volume()) for n in ('S3','DRV','IMU')])
for n,g in fixed.items():
 if n not in ('DRV','IMU'):
  for b in ['DRV','IMU']:
   if overlaps(g,fixed[b]):print('collision',n,b)
with open('revised.csv','w') as f:
 w=csv.writer(f);w.writerow(['pitch_deg','floor_mm','lowest_part','overlaps'])
 for i in range(-100,101):w.writerow(scan(i/4))

for k in (-1,1):moving['SH_proxy'+str(k)]=B(-18,k*29.5,11,12,-4,4)
with open('plug.csv','w') as f:
 w=csv.writer(f);w.writerow(['pitch_deg','floor_mm','lowest_part','overlaps'])
 for i in range(-80,41):w.writerow(scan(i/4))
