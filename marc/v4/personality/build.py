from pathlib import Path
import base64,json,struct,zlib
root=Path(__file__).resolve().parent
three=root/'../../../lab/node_modules/three'
out=[]
for f in sorted((root/'../mechanical/scene').glob('*.stl')):
 n=f.stem
 if not n.startswith(('01_','02_','03_','04_','05_','06_','07_','08_','10_','14_','15_','16_','17_','20_','22_','23_','26_','27_','Ear','S23')):continue
 v=bytearray()
 for tri in struct.iter_unpack('<12fH',f.read_bytes()[84:]):
  v.extend(struct.pack('<9h',*(round(x*100) for x in tri[3:12])))
 out.append([n,base64.b64encode(zlib.compress(v)).decode()])
html=(root/'studio.html').read_text().replace('/*LIB*/','/*'+(three/'LICENSE').read_text()+'*/\n'+(three/'build/three.module.min.js').read_text()).replace('/*MOTION*/',(root/'motion.js').read_text()).replace('/*MODEL*/',json.dumps(out))
(root/'Marc-Studio.html').write_text(html)
