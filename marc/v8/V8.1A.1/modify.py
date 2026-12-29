from pathlib import Path
p=Path('assemble.py')
s=p.read_text().replace('Marc-V8.1A.blend','Marc-V8.1A.1.blend').replace('Marc V8.1A •','Marc V8.1A.1 •').replace('Hide 01, 02, 03 and 07 to inspect the pitch assembly.', 'Hide 01, 02, 07 and the lid to see the pitch assembly. Carrier housings are integrated into A8 Tub. Cross tube requires a fitted joint.')
s=s.replace("('guide','lower'","('10_carrier','guide','lower'")
s=s.replace('for c in list(b.data.collections):',"""for path in sorted((D/'revised').glob('*.stl')):
 n=path.stem
 for dest in [n,'A8 '+n,'R '+n,'L '+n]:
  o=b.data.objects.get(dest)
  if not o:continue
  b.ops.wm.stl_import(filepath=str(path),use_scene_unit=False)
  tmp=b.context.object;col=o.active_material
  o.data=tmp.data;o.data.materials.append(col);b.data.objects.remove(tmp,do_unlink=True)
  o['Revision']='V8.1A.1'
  print('replace',dest,tuple(o.scale))
for c in list(b.data.collections):""")
s=s.split("s.frame_set(24);camera")[0]+'''
s.frame_set(1)
def only(names):
 for o in s.objects:
  if o.type in ('MESH','CURVE') and o.name!='Plane':o.hide_render=not o.name.startswith(tuple(names))
only(['A8 Tub','A8 Tie','R ST','R servo','R case','R horn','L 11','R 11','R 6804','L 6804','A8 Retainer','L inner','R inner','R 13','L 13'])
camera((-210,-365,450),(26,0,1),224);render('Pivot')
only(['R inner','R core','R rear','R 624','R bridge','R motor','R gearbox','R hub','R disc','R rim','R 11','A8 Tie'])
camera((-105,-540,245),(34,61,0),221);render('Spokes')
only(['R inner','A8 Tie','R motor','R gearbox','R 11'])
camera((-310,-300,370),(-11,58,0),108);render('Socket')
only(['20_bezel','22_frame','23_back'])
for n,x in [('20_bezel',-45),('23_back',46)]:b.data.objects[n].location.x+=x
camera((460,275,270),(-3,0,92),295);render('Head')
'''
p.write_text(s)
