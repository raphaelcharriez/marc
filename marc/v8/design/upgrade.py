from pathlib import Path
import json
v=next(v for v in json.loads(Path('../lab/wild/clips.json').read_text()) if v['id']==529)
Path('Popcorn.json').write_text(json.dumps([[q[8]/10000,q[7]/10000] for q in v['frames'][0]]))
p=Path('assemble.py');s=p.read_text().replace('s.frame_end=121','s.frame_end=271').replace('s.frame_set(1)\nfor area','''import json
for f,(r,y) in enumerate(json.loads((D/'Popcorn.json').read_text())):
 pitch.rotation_euler.y=r;yaw.rotation_euler.z=y
 for o in [pitch,yaw]:o.keyframe_insert(data_path='rotation_euler',frame=122+f)
s.timeline_markers.new('Popcorn • 50 Hz sample, slow study',frame=122)
s.frame_set(1)
for area''').replace("if n in ('Tub','Lid')","if n.startswith('Guard') or n in ('Tub','Lid')").replace("if n in ('Tie','Retainer'):","if n.startswith('Guard') or n in ('Tie','Retainer'):").replace("if n=='ST3215'","if n=='ST3215'").replace("s.render.filepath='//Preview.png'", """for ob in s.objects:
 if ob.name.startswith('Eye '):
  k=ob.active_material.node_tree.nodes['Principled BSDF'].inputs
  k['Emission Color'].default_value=(1,.32,.007,1);k['Emission Strength'].default_value=2.25
 if ob.name.startswith('Ear'):
  k=ob.active_material.node_tree.nodes['Principled BSDF'].inputs
  k['Emission Color'].default_value=(1,.53,.16,1);k['Emission Strength'].default_value=1.25
s.render.filepath='//Preview.png'""").replace('Frame 1 neutral.', 'Frame 1 neutral. 122–271 slow replay of yaw and hinge only from discovery 529.').replace("s.frame_set(24);camera","s.frame_set(48);camera((-320,550,131),(28,0,65),313);render('Bow')\ns.frame_set(24);camera").replace("render('Frame')","render('Frame')\n")
p.write_text(s)
