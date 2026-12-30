"""Run here using the V8 CAD environment. No mesh changes."""
from model import *
g.update({f.stem:read(f) for f in Path('revised').glob('*.stl')})
def size(k):
 a,b=np.array(g[k].bounding_box()).reshape(2,3)
 return (a+b)/2,b-a
def at(center,dims):
 return M.cube(tuple(dims),True).translate(tuple(center))
results=[]
def screen(label,a,keys):
 for n in keys:
  v=abs((a^g[n]).volume())
  results.append([label,n,round(v,5)])
  if v>.001:print(label,n,round(v,3))
center,dims=size('A8 Bus adapter')
print('Adapter',center,dims)
walls=['A8 Tub','Bay bridge','A8 Shelf','A8 Lid','A8 Drive BEC','Wire Rocker']
screen('baseline',g['A8 Bus adapter'],walls)
# 1.6 mm is a trial thickness. Use a thin bare PCB to isolate planform conflicts.
for axes in itertools.permutations([42,33,1.6]):
 screen('PCB '+'x'.join(map(str,axes)),at(center,axes),walls)
# Anchor the 29 mm section symmetrically in the 32 mm case. No horn.
axis,_=size('R horn')
c,s=size('R ST3215')
print('Servo center',c,'axis',axis,'offset',c[0]-axis[0])
print('Horn pitch',np.linalg.norm(size('R horn_screw0')[0]-size('R horn_screw1')[0]))
targets=['A8 Tub','A8 Shelf','A8 Lid','Bay bridge','R inner','R 6804','R 13_keeper','Wire Rocker']
for n in ['R ST3215','R servo_tail','R horn','R bus']:
 screen(n,g[n],targets)
# Drawing page 6. Shaft extends 3.4 beyond 29 mm face, opposite boss extends 4.1.
shaft=axial(28,0,2.95,c[1]+14.5,c[1]+14.5+3.4)
rear=axial(28,0,3,c[1]-14.5-4.1,c[1]-14.5)
screen('C018 spline',shaft,targets)
screen('C018 rear',rear,targets)
print('Spline and rear',shaft.bounding_box(),rear.bounding_box())
with open('Rocker-fit.csv','w') as f:
 w=csv.writer(f,lineterminator='\n')
 w.writerow(['Neutral trial','V8.4 part','Overlap mm3'])
 w.writerows(results)
