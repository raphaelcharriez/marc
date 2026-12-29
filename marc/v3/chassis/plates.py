from pathlib import Path
import csv,struct,numpy as np
p=Path(__file__).parent.parent/'module'/'plates.py'
src=p.read_text()
exec(src[:src.index("layout('First-fit'")].replace('len(files)==10','len(files)==12').replace('for idx,x,y in parts:', 'for counter,(idx,x,y) in enumerate(parts):').replace('str(idx+1)','str(counter+1)'))
with open('print-list.csv','w') as f:
 w=csv.writer(f);w.writerow(['file','count','width','depth','height','solid_cm3'])
 for i,p in enumerate(files):
  d=p.read_bytes();n=struct.unpack_from('<I',d,80)[0]
  t=np.ndarray((n,3,3),dtype='<f4',buffer=d,offset=96,strides=(50,12,4)).astype(float)
  vol=np.linalg.det(t).sum()/6000
  assert vol>0
  w.writerow([p.stem,2 if i in [4,5,10] else 1,*np.round(t.max((0,1)),2),round(vol,2)])
layout('A-Fit',[(0,52,64),(1,72,116)])
layout('B-Pivots',[(2,36,37),(3,110,37),(6,36,86),(7,110,86),(4,36,141),(4,69,141),(5,102,141),(5,135,141)])
layout('C-Deck',[(8,15,30),(11,129,30),(10,129,94),(10,175,94)])
layout('D-Rails',[(9,54,40)])
