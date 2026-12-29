from pathlib import Path
base=Path('../v4/personality')
src=(base/'social.html').read_text()
eyes=src[src.index('function eyes(q)'):src.index('async function init')].replace('tex.needsUpdate=true','').replace('#100f19','#000000')
social=(base/'socialtouch.js').read_text().split('function bindTouch')[0]
s=Path('face.template').read_text().replace('/*MIND*/',Path('mind.js').read_text()).replace('/*MOTION*/',(base/'motion.js').read_text()).replace('/*SOCIAL*/',social).replace('/*EYES*/',eyes)
Path('app/src/main/assets/face.html').write_text(s)
Path('Marc-Face.html').write_text(s)
