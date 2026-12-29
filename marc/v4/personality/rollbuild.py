from pathlib import Path
s=Path('social.html').read_text().replace('V4.4','V4.5').replace('Touch studio','Motion studio').replace('Five quick taps start a 30-second sulk. Try apologizing!','Five quick taps make him roll away for 30 seconds. Press I’m sorry to invite him back early.').replace('Boop the center or try five quick pokes.','Poke five times to see him roll away.')
s=s.replace('<span id="yaw">','<span id="travel"></span>·<span id="yaw">').replace('let grudge=0',Path('roll.js').read_text()+'\nlet grudge=0')
s=s.replace("onclick=()=>{selectMode('Auto');p=", "onclick=()=>{home();selectMode('Auto');p=")
s=s.replace('grudge=now;touch=null','grudge=now;returnDelay=0;touch=null').replace('sorry=performance.now();','sorry=performance.now();returnDelay=sorry+780;').replace('if(grudge)return','if(grudge||sorry&&now<returnDelay)return')
s=s.replace('age>=3.5','age>=5.4').replace('(3.5-age)','(5.4-age)').replace("age<1.4?'Really?':'Okay, friends again.'","age<.8?'Really?':travel>1?'Coming back…':'Okay, friends again.'")
s=s.replace("age<17?'Ignoring you':'Sneaking a peek'","travel<179?'Backing away':age<17?'Ignoring you':'Sneaking a peek'")
s=s.replace('new T.OrthographicCamera(-150,150,150,-150,1,2000)','new T.PerspectiveCamera(29,1,1,2000)').replace('pivot.position.x=28;scene.add(pivot)','const robot=new T.Group(),wheels=[];scene.add(robot);floorMarks(T);pivot.position.x=28;robot.add(pivot)')
s=s.replace('else if(/^0[1-8]/.test(n))scene.add(o)','''else if(/^0[4-7]/.test(n)){
  let x=/^0[45]/.test(n)?-18:93
  g.translate(-x,0,0);o.position.x=x;wheels.push(o);robot.add(o)
 }else if(/^0[1-8]/.test(n))robot.add(o)''').replace('scene.add(shadow)','robot.add(shadow)')
s=s.replace('let s=Math.max(139,158*h/w);cam.top=s;cam.bottom=-s;cam.left=-s*w/h;cam.right=-cam.left','let s=Math.max(161,181*h/w);cam.fov=360/Math.PI*Math.atan(s/630);cam.aspect=w/h')
s=s.replace('react(q,ms,dt);pivot.rotation','''react(q,ms,dt)
 let lean=advance(dt,ms)
 robot.position.x=travel
 for(let wheel of wheels)wheel.rotation.y=travel/34
 q.pitch=clamp(q.pitch+lean,-6,6)
 $('travel').textContent=(speed>1?'Backing away':speed< -1?'Returning':travel>1?'Away':'Home')+' · '+(travel/10).toFixed(1)+' cm'
 pivot.rotation''')
s=s.replace('cam.zoom=zoom','cam.zoom=zoom/(1+travel/180*Math.max(0,Math.abs(Math.sin(angle))-.57)*1.56)')
s=s.replace('cam.position.set(12-r','let anchor=12+travel*Math.max(0,(Math.abs(Math.sin(angle))-.51)*.92,-Math.cos(angle)*.92);cam.position.set(anchor-r').replace('cam.lookAt(12,0,62)','cam.lookAt(anchor,0,62)')
Path('rolling.html').write_text(s)
exec(Path('build.py').read_text().replace('studio.html','rolling.html').replace('Marc-Studio.html','Marc-Roll.html'))
