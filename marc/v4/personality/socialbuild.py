from pathlib import Path
js=Path('touch.js').read_text()
js=js.replace("selectMode('Auto')",Path('social.js').read_text()+"\nselectMode('Auto')").replace('touch=null;count=0;previousTap=-Infinity','clearMood();touch=null;count=0;previousTap=-Infinity')
js=js.replace(' count=now-',""" if(grudge)return
 sorry=0
 count=now-""").replace(' touch={pointer',""" if(mode==='Auto'&&count>=5){grudge=now;touch=null;$('sorry').disabled=false;return}
 let dx=Math.abs(uv.x-.5),dy=Math.abs(uv.y-.5)
 touch={auto:mode==='Auto',action:mode==='Auto'&&count<3&&dx<.063&&dy<.16?'boop':'',eye:dx>.063&&dx<.23&&dy<.25,travel:0,stroke:0,pointer""")
js=js.replace('function react(q,ms,dt){','function react(q,ms,dt){\n if(special(q,ms))return').replace('if(uv){touch.u','''if(uv){
    let dx=Math.abs(touch.u-uv.x),dy=Math.abs(touch.v-(1-uv.y))
    touch.travel+=Math.hypot(dx,dy)
    if(uv.y>.68)touch.stroke+=dx
    touch.u''').replace('if(!e.isPrimary)return\n  view.setPointerCapture','if(!e.isPrimary){if(touch&&!touch.released&&hit(e))touch.cover=true;return}\n  view.setPointerCapture')
js=js.replace("if(touch?.pointer===e.pointerId)touch.released","if(touch?.pointer===e.pointerId){if(touch.action&&touch.action!=='boop'){count=0;previousTap=-Infinity}}\n  if(touch?.pointer===e.pointerId)touch.released")
js=js.replace('Hold his face or poke him three times.','Boop the center or try five quick pokes.')
Path('socialtouch.js').write_text(js)
build=Path('touchbuild.py').read_text().replace('touch.js','socialtouch.js').replace('V4.3','V4.4').replace('Marc-Touch.html','Marc-Social.html').replace("'touch.html'","'social.html'")
build=build.replace("Path('social.html').write_text(s)",'''s=s.replace('110*k+q.gaze','(110-48*(q.cross||0))*k+q.gaze').replace('<strong>Touch response</strong>','<strong>Touch</strong>').replace('<span id="reaction"', '<div class="row"><button id="sound">Purr off</button><button id="sorry" disabled>I’m sorry</button></div><span id="reaction"').replace('<div class="grid">','<details style="margin:0 10px 15px"><summary style="cursor:pointer">Try these gestures in Auto</summary><p class="hint">Tap the center to boop. Rub across the top to pet him, wiggle on his cheeks to tickle, or hold an eye to make him peek. Rest a finger for three seconds for a nap. Five quick taps start a 30-second sulk. Try apologizing!</p></details><div class="grid">')
Path('social.html').write_text(s)''')
exec(build)
