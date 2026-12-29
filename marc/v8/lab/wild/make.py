import base64,pathlib
P=pathlib.Path
root=P('../../../../lab/node_modules/three')
geo=(root/'examples/jsm/geometries/RoundedBoxGeometry.js').read_text().split("from 'three';")[1].split('export {')[0]
lib=base64.b64encode((root/'build/three.module.min.js').read_bytes()).decode()
P('Marc-Wild.html').write_text(P('player.html').read_text().replace('LIBRARY',lib).replace('GEOMETRY',geo).replace('TRAJECTORIES',P('clips.json').read_text()).replace('LICENSE_TEXT',(root/'LICENSE').read_text()))
