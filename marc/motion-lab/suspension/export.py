from prototype import *
out=Path('kit');out.mkdir(exist_ok=True)
def emit(name,g):
 printfile(name,g)
 p=Path('print')/(name+'.stl')
 q=importmesh(p)
 assert len(q.decompose())==1 and q.status()==md.Error.NoError
 (out/p.name).write_bytes(p.read_bytes())
for n,g in [('deck',deck.rotate((180,0,0))),('rail',rail)]:emit(n,g)
for s in 'RL':
 for n,g in [('carrier',case),('keeper',keeper)]:
  if s=='L':g=g.mirror((0,1,0))
  emit(n+'_'+s,g.rotate((90 if s=='R' else -90,0,0)))
for name,r,length in [('stop',2.98,12.9),('lock_top',4.35,16.5),('lock_bottom',4.35,3.6)]:
 emit(name,ring(0,r,2.16,0,length))
top=deck^B(27.5,59,59,15,21,25)
bottom=rail^B(27.5,58,59,17,-21,-17)
bottom+=B(27.5,51.25,59,4,-20.5,-17.5)+B(4,54,12,3,-20.5,-17.5)
emit('bench_top',top);emit('bench_bottom',bottom)
for n,g in {**hardware,'case':case,'keeper':keeper,'top':top,'bottom':bottom,'bearing':db['6804_R'],'servo':db['ST3215_R']}.items():
 stl(Path('scene')/(n+'.stl'),g)
emit('stop_short_travel',ring(0,2.98,2.16,0,13.5))
emit('shim_short_travel',ring(0,4.35,2.16,0,.6))
for g in (top,bottom):
 assert not list(hits(g,hardware))
 for z in (-3.6,0,3.6):
  assert not list(hits(g,{j:v.translate((0,0,z)) for j,v in moving.items()}))
for n,g in hardware.items():
 assert not list(hits(g,{j:b for j,b in hardware.items() if j!=n}))
 assert not list(hits(g,fixed))
for n in ('14_deck','15_rails','DRV','IMU'):
 assert not list(hits(fixed[n],{j:v for j,v in fixed.items() if j!=n}))
