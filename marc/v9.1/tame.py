from discover import *
p=np.load('bank.npz')['p']
out={}
for scale in [.27,.34,.40]:
 exec(src.replace('.285*v',str(.285*scale)+'*v'))
 for mu in [.25,.5]:
  sim=run(1,mu,wheel_scale=.41)
  out[str((scale,mu))]=batch(sim,p)
np.savez('variants.npz',**out)
