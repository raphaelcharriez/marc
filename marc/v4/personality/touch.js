// Pointer coordinates are projected onto the phone, not the full viewport.
let touch=null,count=0,previousTap=-Infinity
const modes=['Auto','Lick','Grumpy','Off']
function selectMode(mode){
 touch=null;count=0;previousTap=-Infinity
 for(let b of $('modes').children)b.classList.toggle('on',b.textContent===mode)
 $('modes').dataset.mode=mode
 $('reaction').textContent=mode==='Off'?'Drag anywhere to orbit.':mode==='Auto'?'Hold his face or poke him three times.':'Touch his face and slide your finger.'
}
for(let m of modes){
 let b=document.createElement('button');b.textContent=m;b.onclick=()=>selectMode(m);$('modes').append(b)
}
selectMode('Auto')
function beginTouch(uv,pointer){
 let now=performance.now(),mode=$('modes').dataset.mode
 count=now-previousTap<1600?count+1:1;previousTap=now
 let kind=mode==='Auto'?(count>=3?'Grumpy':count===2||p.play>.45?'Lick':'Watch'):mode
 touch={pointer,kind,born:now,x:uv.x,y:1-uv.y,u:uv.x,v:1-uv.y}
}
function react(q,ms,dt){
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
 $('reaction').textContent=$('modes').dataset.mode==='Auto'?'Hold his face or poke him three times.':'Touch his face and slide your finger.'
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
  if(!e.isPrimary)return
  view.setPointerCapture(e.pointerId)
  let uv=$('modes').dataset.mode!=='Off'&&hit(e)
  if(uv)beginTouch(uv,e.pointerId)
  else drag=[e.clientX,e.clientY]
 }
 view.onpointermove=e=>{
  if(!e.isPrimary)return
  if(drag){angle-=(e.clientX-drag[0])*.009;elev=clamp(elev+(e.clientY-drag[1])*.008,-.16,1.25);drag=[e.clientX,e.clientY];return}
  if(touch?.pointer===e.pointerId&&!touch.released){
   let uv=hit(e);if(uv){touch.u=uv.x;touch.v=1-uv.y}
  }
 }
 view.onlostpointercapture=e=>{
  if(!e.isPrimary)return
  drag=null
  if(touch?.pointer===e.pointerId)touch.released=Math.max(performance.now(),touch.born+720)
 }
}
