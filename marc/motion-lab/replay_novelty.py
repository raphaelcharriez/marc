from novelty import *
archive=json.load(open(out/'archive.json'))
cases=[(1,5,1),(.83,4.8,2),(1.17,5.1,0),(.97,4.9,0),(1.08,5,2)]
def check(j):
 i,p,d,m=archive[j]
 if 13 not in models:models[13]=build(variants[13])
 return [[float(np.sqrt(np.mean((e-d)**2))),*r] for e,r in [episode(models[13],.25,np.array(p),*case) for case in cases]]
if __name__=='__main__':
 with mp.get_context('spawn').Pool(6) as pool:tests=pool.map(check,range(len(archive)))
 with open(out/'transfer.csv','w') as f:
  w=csv.writer(f);w.writerow('clip design case rms passed yawSpan pitchSpan gap radius end peakNm endX endY endYaw'.split())
  for j,t in enumerate(tests):
   for k,r in enumerate(t):w.writerow([j,archive[j][0],k,*r])
 json.dump(tests,open(out/'tests.json','w'))
