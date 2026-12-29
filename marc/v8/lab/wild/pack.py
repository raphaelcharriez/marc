from inspect_moves import *
import json,pathlib
P=pathlib.Path
order=[568,529,633,538,599,52]
order+=[int(i) for i in np.where(ok)[0] if i not in order]
clips=[]
for i in order:
 clips.append(dict(id=i,stats=np.array([a[i],b[i]]).round(5).tolist(),frames=np.rint(q[:,i]*10000).astype(int).tolist()))
P('clips.json').write_text(json.dumps(clips,separators=(',',':')))
graphics=P('geometry.js').read_text()
P('player.html').write_text(P('template.html').read_text().replace('GRAPHICS',graphics))
