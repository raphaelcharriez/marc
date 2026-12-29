let queued;self.onmessage=e=>queued=e
// A batch uses a snapshot of ratings, with no external requests.
const M=await loadMujoco({locateFile:x=>x,wasmBinary:Uint8Array.from(atob('BINARY64'),c=>c.charCodeAt(0))})
const models=[.25,.5].map(mu=>{
 const m=M.MjModel.from_xml_string('MODEL_XML'.replaceAll('friction="0.25"','friction="'+mu+'"'))
 return [m,new M.MjData(m)]
})
function simulate(p,s){
 let [m,d]=models[s]; M.mj_resetData(m,d)
 const u=d.ctrl,q=d.qpos,force=d.actuator_force
 let bias=0
 for(let i=0;i<160;i++){u[1]=bias;M.mj_step(m,d);bias+=.006*q[5]}
 let frames=[],prev,travel=[0,0,0,0],radius=0,lift=0,peak=0,I=0,J=0,end=0,lo=Array(5).fill(Infinity),hi=Array(5).fill(-Infinity)
 for(let i=0;i<750;i++){
  let t=i*.004,e=Math.max(0,Math.min(1,t/.25,(2.65-t)/.25)),z=0,v=[0,0,0,0]
  for(let j=0;j<14;j++){let h=(t-.12-j*2.41/13)/p[56],a=Math.exp(-.5*h*h);z+=a;for(let k=0;k<4;k++)v[k]+=a*p[4*j+k]}
  let [f,r,h,b]=v.map(x=>e*Math.tanh(x/z))
  u[0]=.413*h;u[1]=bias-.098*b;u[2]=4.8*(f-r);u[3]=4.8*(f+r)
  M.mj_step(m,d)
  let [X,Y,Z,w,x,y,zq,H,P]=q
  let pitch=Math.asin(2*(w*y-zq*x)),yaw=Math.atan2(2*(w*zq+x*y),1-2*(y*y+zq*zq)),roll=Math.atan2(2*(w*x+y*zq),1-2*(x*x+y*y))
  end=Math.hypot(X,Y);radius=Math.max(radius,end)
  lift=Math.max(lift,Z-.034+.084*Math.abs(roll)+Math.max(-.046*(pitch+P),.065*(pitch+P)))
  peak=Math.max(peak,Math.abs(force[1]))
  I+=(.07+.60*Math.abs(force[2])/.166713)**2;J+=(.07+.60*Math.abs(force[3])/.166713)**2
  if(!(radius<.174&&Math.abs(pitch)<.14&&Math.abs(H)<.442&&Math.abs(roll)<.025&&lift<.0007&&peak<.38&&Math.abs(yaw)<1.95))return null
  let a=[yaw,pitch,H,X,Y];for(let j=0;j<5;j++){lo[j]=Math.min(lo[j],a[j]);hi[j]=Math.max(hi[j],a[j])}
  if(i)travel[0]+=Math.hypot(X-prevX,Y-prevY)
  var prevX=X,prevY=Y
  if(i%5===0){
   if(prev)for(let j=0;j<3;j++)travel[j+1]+=Math.abs(a[j]-prev[j])
   prev=a;frames.push(Array.from(q,x=>Math.round(x*10000)))
  }
 }
 const rms=Math.sqrt(Math.max(I,J)/750)
 if(!(rms<.168))return null
 const span=hi.map((x,i)=>x-lo[i])
 return {stats:[...travel,end,...span.slice(0,3),radius,lift,peak,rms,...span.slice(3),yawEnd(),1],frames}
 function yawEnd(){return Math.atan2(2*(q[3]*q[6]+q[4]*q[5]),1-2*(q[5]**2+q[6]**2))}
}
function dist(a,b){let s=0;for(let i=0;i<a.length;i++)s+=(a[i]-b[i])**2;return s/a.length}
function features(stats,frames){
 let f=[]
 for(let s=0;s<2;s++){
  const a=stats[s];f.push(a[0]/.11,a[1],a[2]/.43,a[3]/1.7,a[4]/.076,a[5]/.72,a[6]/.12,a[7]/.45,a[14]/.82)
  for(let j=15;j<144;j+=20){let q=frames[s][j];f.push(q[0]/620,q[1]/620,q[6]/3800,q[7]/3300,q[8]/910)}
 }
 return f
}
const random=a=>a[Math.floor(Math.random()*a.length)]
const noise=()=>Math.sqrt(-2*Math.log(1-Math.random()))*Math.sin(6.283185*Math.random())
self.onmessage=({data:{pool,scale,target}})=>{
 try{
 let rated=pool.filter(c=>c.vote),likes=pool.filter(c=>c.vote===1)
 if(!likes.length)likes=pool.filter(c=>c.vote>0)
 const parents=target==null?likes:likes.filter(c=>c.id===target)
 // Gaussian kernel regression on trajectory and aggregate motion descriptors.
 function predict(x){let sum=0,weight=.15
 for(const r of rated){let w=Math.exp(-dist(x,r.x)/.36);sum+=w*r.vote;weight+=w}
 return sum/weight}
 let candidates=[],pass=0
 for(let i=0;i<72;i++){
  if(i%6===0)postMessage({progress:i})
  let a=random(parents),b=random(likes),p=a.p.slice(),channel=i%4
  if(a!==b&&i%3==0)for(let j=channel;j<56;j+=4)p[j]=.55*p[j]+.45*b.p[j];else b=a
  let amp=scale*(.12+.5*Math.random())
  for(let j=0;j<56;j++)p[j]+=noise()*amp*(j%4===channel?1.45:.65)
  p[56]=Math.min(.34,Math.max(.06,p[56]+noise()*.022*scale))
  let wood=simulate(p,0);if(!wood)continue
  let mat=simulate(p,1);if(!mat)continue
  pass++
  let stats=[wood.stats,mat.stats],frames=[wood.frames,mat.frames],x=features(stats,frames)
  let novelty=Math.sqrt(Math.min(...pool.map(c=>dist(x,c.x))))
  if(novelty<.065)continue
  let score=predict(x)+.45*Math.min(novelty,.45*scale)
  candidates.push({stats,frames,x,score,p,parents:[...new Set([a.id,b.id])]})
 }
 const picks=[]
 while(candidates.length&&picks.length<3){
  candidates.sort((a,b)=>b.score-a.score)
  let best=candidates.shift();picks.push(best)
  candidates=candidates.filter(c=>dist(c.x,best.x)>.016)
  for(let c of candidates)c.score+=.21*Math.min(.75,Math.sqrt(dist(c.x,best.x)))
 }
 postMessage({pass,picks})
 }catch(e){postMessage({error:String(e)})}
}

if(queued)self.onmessage(queued)
