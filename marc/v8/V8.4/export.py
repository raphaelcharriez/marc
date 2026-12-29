from route import *
out=Path('revised');out.mkdir(exist_ok=True)
change=['L inner','L 11_boss','A8 Retainer','A8 Tub','A8 Lid','A8 Shelf','A8 Pack','Pack bridge','Bay bridge','20_bezel','22_frame','23_back','27_collar','29_spindle','Shoe1','Shoe-1']
for n,a in {**g,**hardware}.items():
 if n in changed or n in change or n.startswith(('A8 Feather','A8 Driver','A8 IMU')) or n in hardware:stl(out/(n+'.stl'),a)
for n,p in routes.items():stl(out/('Wire '+n+'.stl'),path(p,1.25 if n.startswith('Ear') else 1.75))
json.dump(routes,open('Routes.json','w'))
