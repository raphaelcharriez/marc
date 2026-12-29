// All distances in millimetres. Planning and hard limits are separate.
const posts=[[0,-265],[0,265]],bodyRadius=170,postRadius=36,hard=bodyRadius+postRadius
let course=true,path=[],routeKey='',routeLine,props,arena,retreat=180
const distance=(a,b)=>Math.hypot(a[0]-b[0],a[1]-b[1])
function clear(a,b,r){
 const dx=b[0]-a[0],dy=b[1]-a[1]
 return posts.every(([x,y])=>{
  const t=clamp(((x-a[0])*dx+(y-a[1])*dy)/(dx*dx+dy*dy||1),0,1)
  return Math.hypot(x-a[0]-t*dx,y-a[1]-t*dy)>=r
 })
}
function accessible(g){
 for(const c of posts){
  let d=distance(g,c)
  if(d<229)return d<.01?[c[0]+229,c[1]]:g.map((v,i)=>c[i]+(v-c[i])*229/d)
 }
 return g
}
const nodes=posts.flatMap(([x,y])=>Array.from({length:16},(_,i)=>[x+244*Math.cos(i*Math.PI/8),y+244*Math.sin(i*Math.PI/8)]))
function plan(a,b){
 const pts=[a,b,...nodes],cost=pts.map(()=>Infinity),from=[],seen=new Set()
 cost[0]=0
 while(true){
  let i=-1
  for(let j=0;j<pts.length;j++)if(!seen.has(j)&&cost[j]<(i<0?Infinity:cost[i]))i=j
  if(i<0)return []
  if(i===1)break
  seen.add(i)
  for(let j=1;j<pts.length;j++){
   let next=cost[i]+distance(pts[i],pts[j])
   if(!seen.has(j)&&next<cost[j]&&clear(pts[i],pts[j],i?224:Math.min(224,...posts.map(c=>distance(a,c)-.01)))){
    cost[j]=next;from[j]=i
   }
  }
 }
 let out=[]
 for(let i=1;i;i=from[i])out.unshift(pts[i])
 return out
}
function navigate(){
 if(!course||!goal){routeKey='';path=[];return}
 let a=[base.x,base.y],dest=accessible(goal),key=phase+goal.join()
 if(key!==routeKey||!path.length){
  path=plan(a,dest);routeKey=key
 }
 while(path.length>1&&distance(a,path[0])<13)path.shift()
}
function backRoom(){
 if(!course)return 180
 let a=[base.x,base.y]
 for(let d=180;d>=0;d-=2){
  let b=[a[0]+d*Math.cos(base.heading),a[1]+d*Math.sin(base.heading)]
  if(clear(a,b,hard)&&Math.hypot(...b)<=555)return d
 }
 return 0
}
function setupCourse(T){
 props=new T.Group();scene.add(props)
 function disk(x,y,r,z,h,color){
  let m=new T.Mesh(new T.CylinderGeometry(r,r,h,48),new T.MeshStandardMaterial({color,roughness:.8}))
  m.rotation.x=Math.PI/2;m.position.set(x,y,z+h/2);props.add(m)
 }
 posts.forEach(([x,y],i)=>{
  disk(x,y,36,-34,69,i?0x38b6aa:0x7a66cd)
  disk(x,y,36.1,13,8,0xfff6d9);disk(x,y,31,35,5,i?0x259888:0x5944aa)
  disk(x,y,17,40,5,i?0x38b6aa:0x7a66cd)
 })
 routeLine=new T.Line(new T.BufferGeometry(),new T.LineDashedMaterial({color:0x8156d9,dashSize:13,gapSize:10,transparent:true,opacity:.85}))
 scene.add(routeLine)
 $('course').onchange=e=>{course=e.target.checked;routeKey='';path=[];$('reset').click()}
}
function showCourse(T){
 props.visible=course&&mode!=='Close-up'
 arena.scale.setScalar(course?1.95:1)
 routeLine.visible=props.visible&&path.length>0&&!grudge&&!sorry&&$('trail').checked
 if(routeLine.visible){
  routeLine.geometry.dispose()
  routeLine.geometry=new T.BufferGeometry().setFromPoints([[base.x,base.y],...path].map(([x,y])=>new T.Vector3(x,y,-33)))
  routeLine.computeLineDistances()
 }
}
