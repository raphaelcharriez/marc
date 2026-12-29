from trials import *
with open(root/'training.csv','w') as f:
 w=csv.writer(f);w.writerow('arm aft pre rt n_pass n_tests'.split())
 for a,o in [(30,21),(30,22),(28,21),(30,20)]:
  for pre,rt in [(4,.36),(4,.24),(5,.28),(5,.22),(3,.23),(5,.36)]:
   params.update(pre=pre,rt=rt)
   _,res=run(a,o,'tune',range(16))
   w.writerow([a,o,pre,rt,sum(r[6] for r in res),len(res)]);f.flush()
