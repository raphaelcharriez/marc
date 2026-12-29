// CAD +X points toward the back, wheel axes run along Y. Lengths in mm.
let travel=0,speed=0,returnDelay=0
function home(){travel=speed=returnDelay=0}
function advance(dt,ms){
 const away=!!grudge
 const target=away?180:0
 let wait=ms<returnDelay
 let limit=away?170+45*p.energy:45+22*p.energy-12*p.shy
 // Small time steps keep braking predictable across render rates.
 let old=speed
 while(dt>0){
  const h=Math.min(dt,.008);dt-=h
  const err=target-travel,acc=away?510:180
  let v=wait?0:Math.sign(err)*Math.min(limit,Math.sqrt(2*acc*.88*Math.abs(err)),Math.abs(err)*7)
  speed+=clamp(v-speed,-acc*h,acc*h)
  travel=clamp(travel+speed*h,0,180)
  if(Math.abs(err)<.12&&Math.abs(speed)<1){travel=target;speed=0}
 }
 return clamp((speed-old)*.12,-.8,.8)
}
function floorMarks(T){
 let tile=document.createElement('canvas');tile.width=tile.height=1024
 let pen=tile.getContext('2d')
 for(let i=-14;i<=14;i++)for(let j=-14;j<=14;j++){
  let opacity=.33*Math.max(0,1-Math.hypot(i,j)/14)
  pen.fillStyle='rgba(92,77,138,'+opacity+')';pen.beginPath();pen.arc(512+i*36,512+j*36,1.55,0,7);pen.fill()
 }
 pen.strokeStyle='#8471be66';pen.lineWidth=1.6;pen.setLineDash([7,8]);pen.beginPath();pen.ellipse(512,512,133,130,0,0,Math.PI*2);pen.stroke()
 let floor=new T.Mesh(new T.PlaneGeometry(1024,1024),new T.MeshBasicMaterial({map:new T.CanvasTexture(tile),transparent:true,depthWrite:false}))
 floor.position.set(36,0,-34.2);floor.renderOrder=-1;scene.add(floor)
}
