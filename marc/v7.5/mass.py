from pathlib import Path
import numpy as np, csv,math
def geom(p):
 a,b,c=np.ndarray((int.from_bytes(p.read_bytes()[80:84],'little'),3,3),dtype='<f4',buffer=p.read_bytes(),offset=96,strides=(50,12,4)).astype(float).transpose(1,0,2)
 v=(a*np.cross(b,c)).sum(1)/6
 A=np.linalg.norm(np.cross(b-a,c-a),axis=1).sum()/2
 return abs(v.sum()),A,((a+b+c)*v[:,None]).sum(0)/(4*v.sum())
root=Path('../v7.4');src=Path('../motion-lab/suspension/P2/scene')
rows=[]
def add(n,group,sprung,m,p,why,vol=0):
 rows.append([n,group,int(sprung),round(m,3),*[round(i,3) for i in p],why,round(vol,2)])
def printmass(v,a,tp=False):
 # Effective skin thickness proxy 1.2 mm, core 35%. Local overlap is unknown.
 return v*(1.2 if tp else 1.26)/1000*(.35+.65*min(1,1.2*a/v))
proxy={'6805':22,'DRV':2,'Ear':0,'IMU':2,'S23':168,'S3':7,'SG92R':9,'Tongue':1,'shim':.3}
proxy.update({'Power_'+n:m for n,m in zip('Pack Alarm Fuse XT30 Adapter UBEC Latch Button Leads'.split(),[59,8,6,5,13,21,4,3,0])})
for path in sorted((root/'scene').glob('*.stl')):
 n=path.stem;v,a,p=geom(path)
 if n.startswith(('guide_','camera')):continue
 if n.startswith('RGB'):proxy[n]=.6
 if n in proxy:
  if proxy[n]:add(n,'Hardware',1,proxy[n],p,'component input')
 elif n.startswith(('BackScrew','Bolt_','Nut_','TrayBolt_')):add(n,'Metal',1,v*.0078,p,'steel envelope')
 else:add(n,'Print',1,printmass(v,a,n.startswith(('PortPlug','Power_Grommet'))),p,'shell proxy',v)
for k in [1,-1]:
 side='R' if k==1 else 'L'
 for f in sorted((root/'scene').glob('guide_*')):
  n=f.stem[6:];v,a,p=geom(f);p[1]*=k
  if n.startswith('spring'):add(side+n,'Spring',1,.4,p,'half of spring');add(side+n+' bottom','Spring',0,.4,p,'half of spring')
  elif n.startswith(('lower','stop','spacer')):add(side+n,'Print',1,printmass(v,a),p,'shell proxy',v)
  else:add(side+n,'Metal',1,v*(.0085 if n.startswith('guide') else .0078),p,'metal envelope')
 group={p.stem:p for p in [*src.glob('slider*'),*src.glob('rocker*'),*(root/'rocker').glob('*.stl')]}
 for key,f in sorted(group.items()):
  n=key.split('_',1)[1];v,a,p=geom(f);p[1]*=k
  if n in ('encoder','shaft','gearbox','plug','servo_tail','bus'):continue
  if n.startswith(('08_','11_','12_','10_','13_','Medallion')) or n in ['rear','trim','inner','outer','bridge','core','disc','tire','collar93_0']:
   add(side+' '+n,'Print',0,printmass(v,a,n=='tire'),p,'shell proxy',v)
  elif n in ['ST3215','6804','motor','horn','hub'] or n.startswith('624'):
   val={'ST3215':56,'6804':17,'motor':11,'horn':3,'hub':2.5}.get(n,3.2)
   add(side+' '+n,'Hardware',0,val,p,'component input')
  else:add(side+' '+n,'Metal',0,v*(.0085 if n.startswith('insert') or n in ['front_shim','front_tube','rear_in','rear_mid','rear_out','rear_tube'] else .0078),p,'metal envelope')
 add(side+' pod leads','Reserve',0,5,(12,k*40,9),'allowance')
add('Servo BEC 30603003','Hardware',1,34,(92.75,23,13),'regulator with leads')
for n,m,p in [('Body wiring and straps',27,(18,0,10)),('Phone pads and head screws',11,(-3,0,87)),('Body screws',8,(6,0,3)),('Protection allowance',12,(58,0,0))]:add(n,'Reserve',1,m,p,'allowance')
with open('analysis/components.csv','w') as f:
 w=csv.writer(f);w.writerow('item group sprung grams x_mm y_mm z_mm basis solid_mm3'.split());w.writerows(rows)
for name,subset in [('All',rows),('Sprung',[r for r in rows if r[2]]),('Print',[r for r in rows if r[1]=='Print'])]:
 mass=sum(r[3] for r in subset)
 print(name,mass,sum(np.array(r[4:7])*r[3] for r in subset)/mass)
