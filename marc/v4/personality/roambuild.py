from pathlib import Path
s=Path('rolling.html').read_text().replace('V4.5','V4.6')
s=s.replace('</style>','''#drive{display:flex;align-items:center;gap:6px;flex-wrap:wrap;margin-bottom:14px}#drive button{font-size:14px}#directions{margin-left:auto}#activity{font-weight:650;color:#674acd;background:#fffc;padding:9px 12px;border-radius:14px;font-size:13px}
@media(max-width:700px){#drive button{padding:9px 10px;font-size:12px}#directions{margin:4px auto}#status{display:none}.top button{font-size:12px}} </style>''')
s=s.replace('<div class="grid">','''<div id="drive"><button>Explore</button><button>Follow</button><button>Come here</button><button>Stay</button><small id="directions"></small></div><div class="grid">''').replace('<button id="camera">','<span id="activity">Ready</span><button id="camera">')
s=s.replace('Autonomous mode','Automatic expressions').replace('Drag to orbit &nbsp; / &nbsp; Scroll to zoom','Orbit and zoom in Close-up')
s=s.replace('function home(){','function home(){restart();').replace("$('camera').onclick=()=>{","$('camera').onclick=()=>{selectDrive('Close-up');")
s=s.replace('function bindTouch',Path('roam.js').read_text()+'\nfunction bindTouch')
s=s.replace('else drag=[e.clientX,e.clientY]',"""else if(mode==='Close-up')drag=[e.clientX,e.clientY]
  else{pointing=e.pointerId;guideTo(T,ray,view,e)}""")
s=s.replace('  if(drag){','''  if(mode!=='Close-up'&&(pointing===e.pointerId||e.pointerType==='mouse'&&!e.buttons)&&!hit(e))guideTo(T,ray,view,e)
  if(drag){''').replace('  drag=null','  drag=null;pointing=null')
s=s.replace('wheels.push(o)','o.name=n;wheels.push(o)').replace(' bindTouch(T,view)\n',""" createGuide(T)
 for(let b of $('drive').querySelectorAll('button'))b.onclick=()=>selectDrive(b.textContent)
 selectDrive('Explore')
 bindTouch(T,view)
 """)
s=s.replace('view.onwheel=e=>{','view.onwheel=e=>{if(mode!=="Close-up")return;')
s=s[:s.index(' robot.position.x=travel')]+''' moveBase(dt,ms,q,robot,wheels)
 q.pitch=clamp(q.pitch+lean,-6,6)
 '''+s[s.index('pivot.rotation.y=-q.pitch'):]
a=s.index(' let r=630*Math.cos');b=s.index(' $('+"'time'",a)
s=s[:a]+''' if(mode==='Close-up'){
 let az=base.heading+angle,dist=630+travel*.9
 cam.position.set(base.x-dist*Math.cos(elev)*Math.cos(az),base.y-dist*Math.cos(elev)*Math.sin(az),62+dist*Math.sin(elev))
 cam.lookAt(base.x+12*Math.cos(base.heading),base.y+12*Math.sin(base.heading),62);cam.zoom=zoom
 }else{
 cam.position.set(-1250,0,1050);cam.lookAt(0,0,10)
 cam.zoom=Math.tan(cam.fov*Math.PI/360)*1626/Math.max(342,446/cam.aspect,320+travel*.85,(414+travel*.9)/cam.aspect)
 }
 cam.updateProjectionMatrix()
 '''+s[b:]
s=s.replace('161,181','161,181').replace('29,1,1,2000','29,1,1,3200')
Path('explore.html').write_text(s)
exec(Path('build.py').read_text().replace('studio.html','explore.html').replace('Marc-Studio.html','Marc-Explore.html'))
