from springs import *
def wave(p):
 t=np.arange(160)*.02
 freq,phase,amp,ratio,spin=p
 return np.stack([amp*np.sin(2*pi*freq*t+phase),spin*np.sin(2*pi*t),np.sin(2*pi*freq*t),ratio*np.sin(pi*freq*t)],axis=1)
def test(p):
 for i in [0,-1]:
  if i not in models:models[i]=model(i)
 return [episode(models[i],.25,np.zeros(38),custom=wave(p))[1] for i in [0,-1]]
if __name__=='__main__':
 rng=np.random.default_rng(12);bank=[]
 with mp.get_context('spawn').Pool(6) as pool:
  for n in range(8):
   jobs=rng.uniform([3,0,0,0,0],[7,2*pi,1,1,1],(40,5))
   if n:
    for j in range(32):jobs[j]=np.clip(bank[j%8][1]+rng.normal(size=5)*[.15,.3,.1,.1,.1],[3,0,0,0,0],[7,2*pi,1,1,1])
   for p,(a,b) in zip(jobs,pool.map(test,jobs)):
    if a[0] and b[0]:bank.append((a[11]+.5*(a[-1]-b[-1]),p.tolist(),a,b))
   bank.sort(reverse=True)
   print(n,len(bank),bank[0][0],flush=True)
 json.dump(bank,open(out/'bounce.json','w'))
