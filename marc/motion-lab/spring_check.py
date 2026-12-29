from springs import *
archive=json.load(open(out/'archive.json'))
cases=[(1,5,1),(.85,4.75,2),(1.15,5.05,0)]
def replay(job):
 j,i,k=job
 if i not in models:models[i]=model(i)
 return [j,i,k,*episode(models[i],.25,np.array(archive[j][1]),*cases[k])[1]]
if __name__=='__main__':
 tasks=[(j,i,0) for j in range(len(archive)) for i in range(-1,9)]
 tasks+=[(j,i,k) for j,row in enumerate(archive) for i in (-1,row[0]) for k in (1,2)]
 with mp.get_context('spawn').Pool(6) as pool:rows=pool.map(replay,tasks)
 np.savetxt(out/'tests.csv',rows,delimiter=',',header='clip,design,case,pass,yaw,pitch,gap,radius,end,torque,x,y,heading,stroke,common,differential,floor,pivot',comments='',fmt='%.7g')
