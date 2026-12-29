from base import *
def get(n):
 a=np.load('mesh/'+n+'.npz');v,i=np.unique(a['v'].astype('f'),axis=0,return_inverse=True)
 g=M(md.Mesh(v,i.flatten()[a['t']].astype('I')))
 return g if g.volume()>0 else g.mirror((0,1,0)).mirror((0,1,0))
data=json.load(open('bounds.json'))
shapes={n:get(n) for n in data if not n.startswith(('L ','A8 Guard -'))}
tie=read(Path('../V8.1A.3/scene/crossmember.stl'))
def hits(g):
 return [(n,round(abs((g^x).volume()),2)) for n,x in shapes.items() if abs((g^x).volume())>.01]
if __name__=='__main__':
 print('bad',[n for n,g in shapes.items() if g.volume()<=0][:30])
 for dx in [0,-11,-13,-15]:print(dx,hits(tie.translate((dx,0,0))))
 print([n for n in data if data[n][0][:2] in ('01','02','04')])
