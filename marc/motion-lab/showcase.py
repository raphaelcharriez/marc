from evolve import *
rows=json.load(open(out/'results.json'))
frames=[]
with open(out/'transfer.csv','w') as file:
 w=csv.writer(file)
 w.writerow('style trained_on evaluated_on mean_score worst_score'.split())
 for k in range(3):
  top=max((r for r in rows if r[1]==k),key=lambda r:r[5])
  print(k,top[:-2],flush=True)
  idx=top[0];p=np.array(top[-2])
  episode(build(variants[idx]),top[4],p,frames=frames)
  for j,v in enumerate(variants):
   a=build(v)
   scores=[episode(a,v[2],p,*case)[k] for case in [(.85,4.75,2),(1.15,5.05,0),(.93,5.05,2),(1.07,4.75,0)]]
   w.writerow([k,idx,j,np.mean(scores),min(scores)])
json.dump(frames,open(out/'poses.json','w'))
