from spring_bounce import *
from spring_check import archive
bank=json.load(open(out/'bounce.json'))
frames=[]
for j in [72,99]:
 print(j,episode(model(0),.25,np.array(archive[j][1]),frames=frames)[1])
for rank,(_,p,a,b) in enumerate(bank):
 if a[10]>3.45:continue
 tests=[episode(model(0),.25,np.zeros(38),*case,custom=wave(p))[1] for case in [(.85,4.75,2),(1.15,5.05,0),(1,5,1)]]
 if all(r[0] and r[10]<3.6 for r in tests):break
else:raise ValueError
print(rank,p,tests)
for i in (-1,0):print(i,episode(model(i),.25,np.zeros(38),frames=frames,custom=wave(p))[1])
json.dump(frames,open(out/'poses.json','w'))
json.dump([rank,p,tests],open(out/'selection.json','w'))
