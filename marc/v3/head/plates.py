from pathlib import Path
import csv,struct,numpy as np
p=Path(__file__).parent.parent/'module'/'plates.py'
src=p.read_text()
exec(src[:src.index("layout('First-fit'")].replace('len(files)==10','len(files)==11').replace('for idx,x,y in parts:', 'for counter,(idx,x,y) in enumerate(parts):').replace('str(idx+1)','str(counter+1)'))
with open('print-list.csv','w') as f:
 w=csv.writer(f);w.writerow(['file','count','width','depth','height','solid_cm3'])
 for i,p in enumerate(files):
  d=p.read_bytes();n=struct.unpack_from('<I',d,80)[0]
  t=np.ndarray((n,3,3),dtype='<f4',buffer=d,offset=96,strides=(50,12,4)).astype(float)
  vol=np.linalg.det(t).sum()/6000
  assert vol>0
  w.writerow([p.stem,2 if i in [2,5,6] else 1,*np.round(t.max((0,1)),2),round(vol,2)])

layout('A-Journal',[(0,40,83),(10,160,86)])
layout('B-Cartridge',[(1,19,24),(4,19,126),(2,202,30),(2,202,130)])
layout('C-Frame',[(3,17,22),(6,122,38),(6,167,38),(8,132,90),(9,145,164)])
layout('D-Cowl',[(7,47,45)])
layout('E-Ears',[(5,56,77),(5,120,77)])
