// Pointer coordinates are projected onto the phone, not the full viewport.
let touch=null,count=0,previousTap=-Infinity
const modes=['Auto','Lick','Grumpy','Off']
function selectMode(mode){
 clearMood();touch=null;count=0;previousTap=-Infinity
 for(let b of $('modes').children)b.classList.toggle('on',b.textContent===mode)
 $('modes').dataset.mode=mode
 $('reaction').textContent=mode==='Off'?'Drag anywhere to orbit.':mode==='Auto'?'Boop the center or try five quick pokes.':'Touch his face and slide your finger.'
}
for(let m of modes){
 let b=document.createElement('button');b.textContent=m;b.onclick=()=>selectMode(m);$('modes').append(b)
}
let grudge=0,sorry=0,ac,gain
function clearMood(){grudge=sorry=0;$('sorry').disabled=true;quiet()}
function quiet(){if(gain)gain.gain.setTargetAtTime(0,ac.currentTime,.08)}
$('sound').onclick=()=>{
 if(!ac){
  ac=new AudioContext();gain=ac.createGain();gain.gain.value=0;gain.connect(ac.destination)
  let tone=ac.createOscillator(),v=ac.createGain(),flutter=ac.createOscillator(),mod=ac.createGain()
  tone.type='triangle';tone.frequency.value=109;flutter.frequency.value=24;mod.gain.value=.42;v.gain.value=.52
  flutter.connect(mod).connect(v.gain);tone.connect(v).connect(gain);tone.start();flutter.start()
 }
 ac.resume();let on=$('sound').classList.toggle('on');$('sound').textContent=on?'Purr on':'Purr off';if(!on)quiet()
}
document.addEventListener('visibilitychange',()=>{if(document.hidden)quiet()})
$('sorry').onclick=()=>{grudge=0;sorry=performance.now();previousTap=-Infinity;count=0;touch=null;$('sorry').disabled=true}
function special(q,ms){
 let r=touch,kind='',age=0,a=1,x=0
 if(grudge){
  age=(ms-grudge)/1000
  if(age>=30){clearMood();selectHint();return false}
  kind='sulk';a=Math.min(1,age*5,(30-age)/4)
 }else if(sorry){
  age=(ms-sorry)/1000
  if(age>=3.5){sorry=0;selectHint();return false}
  kind='forgive';a=Math.min(1,(3.5-age)*1.5)
 }else if(r&&r.auto){
  age=Math.max(0,(ms-r.born)/1000);x=2*r.u-1
  if(!r.released){
   if(r.cover)r.action='peek'
   else if(r.stroke>.17)r.action='pet'
   else if(r.travel>.32)r.action='tickle'
   else if(age>2.6)r.action='nap'
   else if(age>.59&&r.eye)r.action='peek'
  }
  kind=r.action
  a=Math.min(1,age*9,r.released?1-(ms-r.released)/500:1)
  if(a<=0&&r.released){touch=null;selectHint();quiet();return true}
 }
 if(gain)gain.gain.setTargetAtTime(kind==='pet'&&$('sound').classList.contains('on')&&!document.hidden?.09*a:0,ac.currentTime,.06)
 if(!kind)return false
 let h=1,yaw=0,pitch=0,look=0,c=0,tilt=0,asym=0,color=[255,176,95],label=''
 let wave=Math.sin(age*12),pulse=Math.sin(age*3)
 switch(kind){
 case 'boop':q.cross=a*Math.min(1,age*8);h=1.18;pitch=-3*Math.sin(age*7)*Math.exp(-age*2);label='Boop!';break
 case 'pet':h=.13;c=.8;yaw=x*9;pitch=-2+.65*pulse;color=[255,148,184];label='Purrrrr…';break
 case 'peek':h=.53;asym=.76*(x>0?-1:1);look=x>0?-1.8:1.8;yaw=look*7;pitch=-2;label='I can still see you.';break
 case 'tickle':h=.24;c=1;yaw=wave*9;pitch=3.2*Math.sin(age*16);label='Hee hee!';break
 case 'nap':h=.08;pitch=3.8+.55*Math.sin(age*2);yaw=12*x;color=[124,104,204];label='Zzz…';break
 case 'sulk':{
  let soften=Math.min(1,age/24)
  yaw=-23+soften*13;look=age>17?1.55*Math.max(0,Math.sin(age*2)):-1.5;pitch=-2+3*soften
  h=.34+.46*soften;tilt=-.57*(1-soften);color=[255,45+100*soften,35]
  label=(age<17?'Ignoring you':'Sneaking a peek')+' · '+Math.ceil(30-age)+'s';break}
 case 'forgive':yaw=-21*Math.exp(-age*1.6);look=1.6*Math.exp(-age*2);h=.42+.52*Math.min(1,age);pitch=2*Math.sin(age*6)*Math.exp(-age*.6);tilt=-.36*Math.exp(-age*2);label=age<1.4?'Really?':'Okay, friends again.';color=[255,151,149];break
 }
 let goal={height:h,width:1,curve:c,asym,tilt,yaw,pitch,gaze:look,up:0,heart:0}
 for(let k in goal)q[k]+=(goal[k]-q[k])*a
 if(!p.lock)q.rgb=q.rgb.map((v,i)=>Math.round(v+(color[i]*p.light-v)*a))
 if($('reaction').textContent!==label)$('reaction').textContent=label
 return true
}

selectMode('Auto')
function beginTouch(uv,pointer){
 let now=performance.now(),mode=$('modes').dataset.mode
 if(grudge)return
 sorry=0
 count=now-previousTap<1600?count+1:1;previousTap=now
 let kind=mode==='Auto'?(count>=3?'Grumpy':count===2||p.play>.45?'Lick':'Watch'):mode
 if(mode==='Auto'&&count>=5){grudge=now;touch=null;$('sorry').disabled=false;return}
 let dx=Math.abs(uv.x-.5),dy=Math.abs(uv.y-.5)
 touch={auto:mode==='Auto',action:mode==='Auto'&&count<3&&dx<.063&&dy<.16?'boop':'',eye:dx>.063&&dx<.23&&dy<.25,travel:0,stroke:0,pointer,kind,born:now,x:uv.x,y:1-uv.y,u:uv.x,v:1-uv.y}
}
function react(q,ms,dt){
 if(special(q,ms))return
 let r=touch
 if(!r)return
 let t=(ms-r.born)/1000
 let end=r.released===undefined?0:Math.max(0,(ms-r.released)/1000)
 if(end>.45){selectHint();touch=null;return}
 let a=Math.min(1,t*8)*(.5+.5*Math.cos(Math.PI*end/.45))
 let chase=1-Math.exp(-dt*19)
 r.x+=(r.u-r.x)*chase;r.y+=(r.v-r.y)*chase
 let x=2*r.x-1,y=2*r.y-1
 let mad=r.kind==='Grumpy',lick=r.kind==='Lick'
 let reach=lick?Math.pow(Math.max(0,Math.sin((t-.18)*Math.PI*2.35)),.72):0
 let recoil=mad?Math.exp(-(((t-.25)/.14)**2)):0
 const mix=(u,v)=>u+(v-u)*a
 q.yaw=clamp(mix(q.yaw,9*x+(mad?5*Math.sin(25*t)*Math.exp(-t*2):0)),-25,25)
 q.pitch=clamp(mix(q.pitch,2*y+(mad?-4*recoil+1:2.3*reach)),-6,6)
 q.height=mix(q.height,mad?.44:.9-.29*reach);q.width=mix(q.width,mad?1.29:.93)
 q.tilt=mix(q.tilt,mad?-.52:0);q.curve*=1-a;q.heart*=1-a;q.asym*=1-a
 q.gaze=mix(q.gaze,2.58*x);q.up=mix(q.up,-2*y)
 if(!p.lock)q.rgb=q.rgb.map((v,i)=>Math.round(mix(v,(mad?[255,49,20]:[255,134,151])[i]*p.light)))
 q.poke={x:r.x*1024,y:r.y*480,a,reach,mad}
 $('reaction').textContent=mad?'Okay, that’s enough.':lick?'Mlem!':'What’s that?'
}
function selectHint(){
 $('reaction').textContent=$('modes').dataset.mode==='Auto'?'Boop the center or try five quick pokes.':'Touch his face and slide your finger.'
}
function tongue(q){
 if(!q.poke)return
 let {x,y,a,reach}=q.poke
 ctx.save();ctx.globalAlpha=a
 ctx.strokeStyle='#fff9';ctx.lineWidth=4;ctx.beginPath();ctx.arc(x,y,25,0,2*Math.PI);ctx.stroke()
 if(reach>0){
  let sx=512+q.gaze*60,sy=345-q.up*21,tx=sx+(x-sx)*reach,ty=sy+(y-sy)*reach
  ctx.lineCap='round'
  for(let [color,size] of [['#731b4b',75],['#ff7599',61],['#ffa8bb',9]]){
   ctx.strokeStyle=color;ctx.lineWidth=size*reach;ctx.beginPath();ctx.moveTo(sx,sy)
   ctx.quadraticCurveTo((sx+tx)*.5+35*reach,Math.min(440,sy+65*reach),tx,ty);ctx.stroke()
  }
 }
 ctx.restore()
}
function bindTouch(T,view){
 let ray=new T.Raycaster(),drag=null
 function hit(e){
  let b=view.getBoundingClientRect()
  ray.setFromCamera({x:2*(e.clientX-b.left)/b.width-1,y:1-2*(e.clientY-b.top)/b.height},cam)
  let first=ray.intersectObjects(scene.children,true).find(h=>!h.object.material.transparent)
  return first?.object===screen?first.uv:null
 }
 view.onpointerdown=e=>{
  if(!e.isPrimary){if(touch&&!touch.released&&hit(e))touch.cover=true;return}
  view.setPointerCapture(e.pointerId)
  let uv=$('modes').dataset.mode!=='Off'&&hit(e)
  if(uv)beginTouch(uv,e.pointerId)
  else drag=[e.clientX,e.clientY]
 }
 view.onpointermove=e=>{
  if(!e.isPrimary)return
  if(drag){angle-=(e.clientX-drag[0])*.009;elev=clamp(elev+(e.clientY-drag[1])*.008,-.16,1.25);drag=[e.clientX,e.clientY];return}
  if(touch?.pointer===e.pointerId&&!touch.released){
   let uv=hit(e);if(uv){
    let dx=Math.abs(touch.u-uv.x),dy=Math.abs(touch.v-(1-uv.y))
    touch.travel+=Math.hypot(dx,dy)
    if(uv.y>.68)touch.stroke+=dx
    touch.u=uv.x;touch.v=1-uv.y}
  }
 }
 view.onlostpointercapture=e=>{
  if(!e.isPrimary)return
  drag=null
  if(touch?.pointer===e.pointerId){if(touch.action&&touch.action!=='boop'){count=0;previousTap=-Infinity}}
  if(touch?.pointer===e.pointerId)touch.released=Math.max(performance.now(),touch.born+720)
 }
}
