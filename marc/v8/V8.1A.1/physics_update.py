from pathlib import Path
s=Path('../lab/wild/physics.py').read_text()
s=s[:s.index(' rows=')]+''' head=body='';bars=['',''];acts='';wheels=[0.,0.];mass=moment=load=J=0
 for n,w,x,y,z,src in list(csv.reader(open('mass-study.csv')))[1:]:
  w=float(w)*.001;x=(28-float(x))*.001;y=-float(y)*.001;z=float(z)*.001
  mass+=w;side=n.startswith(('R ','L '));p=n[2:]
  if side and p in ['core','tire','disc','hub','rear','trim']:
   wheels[int(p in ('rear','trim'))]+=w/2;continue
  fixed=(side and not p.startswith(('ST','13_','6804','case','keeper'))) or n.startswith(('Guard','Tie','Retainer'))
  ishead=not fixed and (z>.045 or n=='Neck')
  dims=[.008,.008,.008]
  if n=='S23':dims=[.004,.073,.036]
  if n.startswith(('20_','21_','22_','23_')):dims=[.017,.083,.046]
  if n in ['Tub','Lid']:dims=[.078,.053,.018]
  if n=='Pack':dims=[.029,.016,.008]
  if n=='R ST3215':dims=[.023,.016,.013]
  if side and p in ['inner','outer','08_cover']:dims=[.072,.005,.016]
  if not fixed:
   moment+=9.81*w*x;load+=w;J+=w*(x*x+z*z+(dims[0]**2+dims[2]**2)/3)
  if ishead:x-=.03;z-=.09
  box=f'<geom type="box" size="{dims[0]} {dims[1]} {dims[2]}" mass="{w}" pos="{x} {y} {z}" contype="0" conaffinity="0"/>'
  if ishead:head+=box
  elif fixed:bars[int(y<0)]+=box
  else:body+=box
 print('mass, rotating, static torque, pitch inertia, wheels',mass,load,moment,J,wheels)
''' +s[s.index(' xml=f'):]
s=s.replace("bars.replace('SIDE',str(.060*sign))","bars[j]").replace('.034 if i==0 else .022','wheels[i]').replace(' return m\n',' assert abs(m.body_mass.sum()-mass)<1e-7\n return m\n')
Path('dynamics.py').write_text(s)
