// The base pose is independent of the temporary retreat along local +X.
const base={x:0,y:0,heading:0,v:0,left:0,right:0}
let mode='Explore',phase='Notice',goal=null,until=0,focusUntil=0,turns=0
let guide,orb,pointing=null,visited=0
const wrap=x=>Math.atan2(Math.sin(x),Math.cos(x))
function changePhase(what,target=null,delay=0){
 phase=what;goal=target;until=performance.now()+delay
}
function selectDrive(v){
 mode=v;pointing=null;focusUntil=0
 for(let b of $('drive').querySelectorAll('button'))b.classList.toggle('on',v===b.textContent)
 changePhase(v==='Come here'?'Coming home':v==='Explore'?'Notice':v==='Follow'?'Waiting for you':'Staying put',v==='Come here'?[0,0]:null,v==='Explore'?950:0)
 $('directions').textContent=v==='Close-up'?'Drag outside his face to orbit.':v==='Stay'?'Touch his face to play.':v==='Come here'?'Marc will wait for you at the ring.':'Move your cursor or drag a finger on the floor.'
 $('camera').textContent=v==='Close-up'?'Front view':'Close-up'
}
function restart(){
 Object.assign(base,{x:0,y:0,v:0,heading:0,left:0,right:0})
 turns=0;visited=0;selectDrive('Explore')
}
function guideTo(T,ray,view,e){
 if(!['Explore','Follow'].includes(mode)||grudge||sorry||travel>0||touch&&!touch.released)return
 let b=view.getBoundingClientRect()
 ray.setFromCamera({x:2*(e.clientX-b.left)/b.width-1,y:1-2*(e.clientY-b.top)/b.height},cam)
 let hit=ray.ray.intersectPlane(new T.Plane(new T.Vector3(0,0,1),34),new T.Vector3())
 if(!hit)return
 let scale=Math.max(1,Math.hypot(hit.x,hit.y)/263)
 changePhase('Following',[hit.x/scale,hit.y/scale]);focusUntil=performance.now()+(mode==='Follow'?8000:3500)
}
function createGuide(T){
 guide=new T.Group();scene.add(guide)
 let tint=new T.MeshBasicMaterial({color:0x7653dc,transparent:true,opacity:.76})
 let ring=new T.Mesh(new T.RingGeometry(20,24,64),tint);guide.add(ring)
 orb=new T.Mesh(new T.SphereGeometry(10,24,16),new T.MeshStandardMaterial({color:0xff9142,transparent:true}))
 guide.add(orb)
 let zone=new T.Mesh(new T.RingGeometry(381,383,160),new T.MeshBasicMaterial({color:0x927fc2,transparent:true,opacity:.24}))
 zone.position.z=-34;scene.add(zone)
}
function wander(ms){
 let angle=turns===0?-2.27:Math.atan2(base.y,base.x)+Math.PI+(Math.random()-.5)*2.5
 let length=257+42*Math.random()
 turns++
 changePhase('Exploring',[length*Math.cos(angle),length*Math.sin(angle)])
}
function moveBase(dt,ms,q,robot,wheels){
 let close=mode==='Close-up',social=!!(grudge||sorry||travel>.1||touch||ms-previousTap<1550)
 if(!social&&mode==='Explore'){
  if(phase==='Notice'&&ms>=until)wander(ms)
  else if(phase==='Investigating'&&ms>=until){
   if(visited>=2||Math.random()<.23+p.shy*.3){visited=0;changePhase('Seeking attention',[0,0])}
   else wander(ms)
  }else if(phase==='Look at me!'&&ms>=until)wander(ms)
 }
 if(!social&&phase==='Following'&&ms>focusUntil&&pointing===null){
  if(mode==='Explore')changePhase('Seeking attention',[0,0])
  else changePhase('Waiting for you')
 }
 let following=phase==='Following',returning=phase==='Coming home'||phase==='Seeking attention'
 let error=0,dist=0,desired=0,turn=0
 if(goal&&!social){
  let x=goal[0]-base.x,y=goal[1]-base.y
  dist=Math.hypot(x,y)
  let stop=following?92:phase==='Exploring'?104:0
  error=wrap(Math.atan2(-y,-x)-base.heading)
  if(returning&&dist<4){
   error=wrap(-base.heading)
   if(Math.abs(error)<.045){
    base.x=base.y=base.v=base.heading=0;turn=0;error=0
    if(mode==='Come here')selectDrive('Stay')
    else changePhase('Look at me!',null,3000)
   }
  }else if(phase==='Exploring'&&dist<stop+5){
   visited++
   changePhase('Investigating',goal,1100+1700*p.curiosity)
  }else if(phase!=='Investigating'){
   desired=Math.min((following?116:84)+85*p.energy,Math.max(0,dist-stop)*2.45)*Math.max(0,Math.cos(error))**5
  }
  if(following&&dist<25)error=0
  turn=clamp(error*3.2,-1.85,1.85)
  if(phase==='Investigating')turn=0
 }
 let angular=turn*dt,step=0
 if(social||!goal||close)base.v=0
 else{
  base.v+=clamp(desired-base.v,-340*dt,270*dt)
  step=Math.min(base.v*dt,dist)
  base.x-=step*Math.cos(base.heading+angular/2)
  base.y-=step*Math.sin(base.heading+angular/2)
  base.heading=wrap(base.heading+angular)
 }
 base.left+=(-step+84*angular)/34;base.right+=(-step-84*angular)/34
 robot.rotation.z=base.heading
 robot.position.set(base.x+travel*Math.cos(base.heading),base.y+travel*Math.sin(base.heading),0)
 for(let wheel of wheels)wheel.rotation.y=travel/34+(wheel.name.endsWith('_L')?base.left:base.right)
 guide.visible=!!goal&&!returning&&!social&&!close
 if(guide.visible){
  guide.position.set(goal[0],goal[1],-33.6)
  orb.visible=!following;orb.position.z=18+7*Math.sin(ms*.006)
  guide.children[0].scale.setScalar(1+.12*Math.sin(ms*.007))
 }
 let state=phase
 if(social)state=grudge?'Taking space':travel>0?'Returning':touch?'Playing':'Listening'
 else{
  if(goal){
   q.yaw=clamp(q.yaw+error*14,-25,25);q.gaze=clamp(q.gaze+error*.8,-1,1)
   if(phase==='Investigating'){q.pitch=clamp(q.pitch+3+1.4*Math.sin(ms*.007),-6,6);q.up=-.8}
   if(following&&dist<100)state='Watching you'
  }
  if(phase==='Look at me!'){
   q.yaw=clamp(q.yaw+7*Math.sin(ms*.006),-25,25)
   q.pitch=clamp(q.pitch+1.6*Math.sin(ms*.012),-6,6);q.curve=1;q.height=.3
  }
 }
 $('activity').textContent=state
 $('travel').textContent='From home · '+(Math.hypot(robot.position.x,robot.position.y)/10).toFixed(1)+' cm'
}
