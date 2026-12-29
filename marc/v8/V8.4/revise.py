from pathlib import Path
s=Path('../V8.2/scene.py').read_text().replace('V8.2','V8.3')
s=s.replace("for p in sorted",'''for o in list(s.objects):
 if o.name.startswith(('A8 Shelf bracket','A8 Power bay','A8 Cradle','L 12_backer','BackScrew')):b.data.objects.remove(o,do_unlink=True)
def color(n,c):
 m=b.data.materials.new(n);m.use_nodes=True;m.diffuse_color=(*c,1);m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=m.diffuse_color;return m
amber=color('Service fasteners',(.91,.32,.027))
cable=[color('Loom'+str(i),c) for i,c in enumerate([(.92,.17,.05),(.035,.35,.91),(.87,.45,.02),(.13,.72,.28)])]
for p in sorted''')
s=s.replace('o=b.context.object;o.name=p.stem;o.data.materials.append(mat)','''o=b.context.object;o.name=p.stem
 if not old and not p.stem.startswith(('A8 ','R_clamp','L_clamp')):mat=teal if p.stem.endswith('bridge') else amber
 if p.stem.startswith('Wire '):mat=cable[0 if 'Pack' in p.stem else 1 if 'Motor' in p.stem else 2 if 'Rocker' in p.stem else 3]
 o.data.materials.append(mat)''').replace("'12 Rear cover']","'12 Rear cover','13 Cable routes at neutral']")
s=s.replace('def group(n):','''def group(n):
 if n.startswith('Wire '):return 13
 if n.startswith(('Pack bridge','Bay bridge','pack ','bay ')):return 5
 if n.startswith('Passive'):return 4
 if n.startswith('shelf '):return 6
 if n.startswith(('neck ','lid ')):return 7
 if n.startswith(('stop ','collar ')):return 8
 if n.startswith('rear '):return 12
 if n.startswith(('face ','bridge ','Bridge')):return 11''')
s=s.replace('s.frame_set(1)\nb.data.texts.new','''for o,i in objs.items():
 if i==13:
  for f,v in [(1,False),(2,True)]:
   o.hide_render=v;o.hide_viewport=v;o.keyframe_insert('hide_render',frame=f);o.keyframe_insert('hide_viewport',frame=f)
s.frame_set(1)
b.data.texts.new''').replace('Read Start.html','Group 13 shows schematic harness at frame 1. Read Start.html')
s=s.replace("detail('Frame'", """detail('Routes',[3,4,5,6,13],{},(124,156,446),(19,0,15),228)
detail('Power',[4,5],{},(110,150,460),(38,0,0),202)
detail('Frame'""")
Path('scene.py').write_text(s)
