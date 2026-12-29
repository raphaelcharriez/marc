const mat=(color,roughness=.52)=>new T.MeshStandardMaterial({color,roughness}),white=mat(0xfff3da),seam=mat(0xb3a995),black=mat(0x252428),face=mat(0x08090a,.19),gold=new T.MeshBasicMaterial({color:0xffb531}),pearl=mat(0xe7dac4)
function group(p,x=0,y=0,z=0){let a=new T.Group();p.add(a);a.position.set(x,y,z);return a}
function mesh(p,g,m,x,y,z){let a=new T.Mesh(g,m);a.position.set(x,y,z);p.add(a);return a}
function box(p,m,x,y,z,w,d,h,r){return mesh(p,new RoundedBoxGeometry(w,d,h,3,r),m,x,y,z)}
function disk(p,m,x,y,z,r,h){return mesh(p,new T.CylinderGeometry(r,r,h,48),m,x,y,z)}
const pad=document.createElement('canvas');pad.width=pad.height=128;let ctx=pad.getContext('2d'),grad=ctx.createRadialGradient(64,64,0,64,64,64);grad.addColorStop(0,'#181313b0');grad.addColorStop(1,'#18131300');ctx.fillStyle=grad;ctx.fillRect(0,0,128,128);const shadow=new T.MeshBasicMaterial({map:new T.CanvasTexture(pad),transparent:true,depthWrite:false});
for(let k=0;k<1;k++){
 let el=document.querySelector("article");let cv=el.querySelector('canvas'),renderer=new T.WebGLRenderer({canvas:cv,antialias:true,preserveDrawingBuffer:true});renderer.setSize(920,720,false);
 let scene=new T.Scene(),camera=new T.OrthographicCamera(-230,230,180,-180,1,2500);camera.up.set(0,0,1);scene.background=new T.Color(0xe2d9cb)
 let light=new T.DirectionalLight(0xfff3df,2.35);light.position.set(180,-230,420);scene.add(light,new T.HemisphereLight(0xffffff,0xb7ada0,1.82));let rim=new T.DirectionalLight(0xffffff,1.6);rim.position.set(-100,100,70);scene.add(rim)
 let grid=new T.GridHelper(2600,52,0xc4b8a9,0xd4c9ba);grid.rotation.x=Math.PI/2;scene.add(grid)
 const tub=group(scene),head=group(tub,30,0,90),bars=[],wheels=[],sh=group(scene);
 mesh(sh,new T.PlaneGeometry(288,249),shadow,0,0,.4)
 box(tub,pearl,-8,0,7,136,109,46,19);box(tub,white,-6,0,21,131,107,29,13)
 mesh(tub,new T.CylinderGeometry(21,29,24,36),pearl,30,0,43).rotation.x=Math.PI/2
 box(head,white,0,0,0,79,175,92,26);box(head,face,27,0,0,30,145,72,15)
 for(let s of [1,-1]){

  mesh(head,new T.SphereGeometry(1,24,20),gold,42.5,s*15,0).scale.set(2.3,8.7,17)
  mesh(head,new T.SphereGeometry(1,24,20),white,45,s*15-2,7).scale.set(.9,2.2,3.6)
  let ear=mesh(head,new T.SphereGeometry(1,24,24),new T.MeshStandardMaterial({color:0xffdb92,emissive:0xff9500,emissiveIntensity:.35}),0,s*58,42);ear.scale.set(14,12,25);ear.rotation.x=-s*.13
  let bar=group(tub);bars.push(bar)
  box(bar,pearl,-9,s*61,0,149,17,42,8)
  for(let x of [46,-65]){
    let wheel=group(bar,x,s*84);wheels.push(wheel)
    let tire=mesh(wheel,new T.TorusGeometry(25,9,16,48),black,0,0,0);tire.rotation.x=Math.PI/2
    disk(wheel,black,0,0,0,31,17);disk(wheel,pearl,0,0,0,26,19);disk(wheel,white,0,0,0,21,20)
    disk(wheel,seam,0,s*10,19,2,1);mesh(sh,new T.PlaneGeometry(94,65),shadow,x,s*84,1)
  }
  box(bar,white,-9.5,s*100,0,150,11,35,5)
  for(let x of [46,-65])disk(bar,white,x,s*100,0,17.5,11)
 }
 cv.onpointerdown=e=>cv.setPointerCapture(e.pointerId);cv.onpointermove=e=>{if(cv.hasPointerCapture(e.pointerId)){angle+=e.movementX*.012;draw()}}
 cards.push({renderer,scene,camera,tub,head,bars,wheels,sh,el})
}
function draw(){cards.forEach(({renderer,scene,camera,tub,head,bars,wheels,sh},k)=>{
 let r=clips[task].frames[surf][Math.floor(frame)].map(x=>x/10000);r.splice(8,0,r[8])
 tub.position.set(...r.slice(0,3).map(n=>n*1000));tub.quaternion.set(r[4],r[5],r[6],r[3]);head.rotation.z=r[7];bars.forEach((o,i)=>o.rotation.y=r[8+i]);wheels.forEach((o,i)=>o.rotation.y=r[10+i])
 sh.position.set(tub.position.x,tub.position.y,0);sh.rotation.z=new T.Euler().setFromQuaternion(tub.quaternion,'ZYX').z
 let cx=midX,cy=midY;camera.position.set(cx+800*Math.cos(angle)*Math.cos(high),cy-800*Math.sin(angle)*Math.cos(high),86+800*Math.sin(high));camera.lookAt(cx,cy,86);point('#dot',r[0]*1000-midX,midY-r[1]*1000);renderer.render(scene,camera)
});$('input').value=frame;$('output').value=(frame/50).toFixed(2)+' s'}
