from pathlib import Path
import struct
for folder in ['../v4/mechanical/scene','../motion-lab/suspension/P2/scene']:
 for p in sorted(Path(folder).glob('*.stl')):
  if not any(k in p.stem for k in ["rear","624","guide","carrier","motor"]):continue
  v=list(struct.iter_unpack('12fH',p.read_bytes()[84:]))
  print(p.stem,*[(round(min(t),1),round(max(t),1)) for t in zip(*[x[3:6] for x in v])])
