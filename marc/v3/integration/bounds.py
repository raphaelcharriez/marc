import numpy as np, pathlib
def verts(p):
 return np.fromfile(p,dtype='3f4,(3,3)f4,u2',offset=84)['f1'].reshape(-1,3)
for p in pathlib.Path('../chassis/scene').glob('*.stl'):
 if p.name[:2] in ['01','02','03','04','05','06','07','08']:continue
 a=verts(p)
 print(p.stem,a.min(0).round(1),a.max(0).round(1))
