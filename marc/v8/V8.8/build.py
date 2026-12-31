"""Reuse V8.7 checks and plate writer. Run V8.7 extract.py first."""
from pathlib import Path
src=Path('../V8.7/build.py').read_text().replace("'neutral.npz'","'../V8.7/neutral.npz'")
exec(src[:src.index('for p in [14,13]:')])
old=sum(bars.values(),M())
frame=old
for y in (19,35):
 frame+=B(40,y,22,4,-20.6,-19)
for x in (25,55):
 for dx in (-5,5):
  frame+=B(x+dx,27,2.6,20,-22.6,-20.5)
 frame+=B(x,27,12,3,-22.6,-20.5)
assert len(frame.decompose())==1
bars={'88 frame':frame}
print('Extra PLA cm3',(frame.volume()-old.volume())/1000)
exec(src[src.index('for p in [14,13]:'):src.index("with open('Checks.csv'")])
assert all(v<=.001 for n,k,q,v in results)
print(len(results),'checks')
printables={'88-Frame':frame.rotate((180,0,0))}
exec(src[src.index('for n,a in printables.items():'):].replace('00C-cradle-PETG','00D-frame-PLA'))
