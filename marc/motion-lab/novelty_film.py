from replay_novelty import *
frames=[]
for j in [83,91,133,155]:
 i,p,d,m=archive[j]
 print(j,variants[i])
 episode(build(variants[13]),.25,np.array(p),frames=frames)
json.dump(frames,open(out/'poses.json','w'))
