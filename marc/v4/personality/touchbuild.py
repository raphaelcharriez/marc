from pathlib import Path
s=Path('studio.html').read_text().replace('V4.2','V4.3').replace('Motion studio &nbsp;', 'Touch studio &nbsp;')
s=s.replace('</style>','''#touchbar{background:white;padding:10px 16px;border-radius:18px;margin-bottom:16px;flex-wrap:wrap}#modes{gap:5px}#modes button{font-size:13px;padding:9px 13px}#reaction{font-size:14px;color:#6750c9}@media(max-width:650px){#touchbar{justify-content:center}#touchbar strong{display:none}}</style>''')
s=s.replace('<div class="grid">','''<div id="touchbar" class="row"><strong>Touch response</strong><div id="modes" class="row"></div><span id="reaction" aria-live="polite"></span></div><div class="grid">''')
s=s.replace('function eyes(q){',Path('touch.js').read_text()+'\nfunction eyes(q){').replace('tex.needsUpdate=true','tongue(q);tex.needsUpdate=true')
s=s[:s.index(' let last\n view.onpointerdown')]+' bindTouch(T,view)\n'+s[s.index(' view.onwheel'):]
s=s.replace('pivot.rotation.y=-q.pitch','react(q,ms,dt);pivot.rotation.y=-q.pitch').replace('lastPose=q','lastPose={...q}').replace("p={...defaults};inputs","selectMode('Auto');p={...defaults};inputs").replace('Export cue ↓','Export base cue ↓')
Path('touch.html').write_text(s)
exec(Path('build.py').read_text().replace('studio.html','touch.html').replace('Marc-Studio.html','Marc-Touch.html'))
