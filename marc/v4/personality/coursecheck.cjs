const fs=require('fs'),assert=require('assert')
let ms=0,store={},performance={now:()=>ms},$=x=>store[x]??={querySelectorAll:()=>[]}
let p={energy:.75,shy:.15,curiosity:.6},clamp=(x,l,h)=>Math.max(l,Math.min(h,x)),grudge=0,sorry=0,travel=0,touch=null,previousTap=-Infinity
const robot={rotation:{},position:{set(x,y){this.x=x;this.y=y}}}
let code=fs.readFileSync('course.html','utf8'),seed=42
Math.random=()=>((seed=seed*16807%2147483647)/2147483647)
eval(fs.readFileSync('course.js','utf8')+code.slice(code.indexOf('const base={'),code.indexOf('function bindTouch'))+`
guide={position:{set(){}},children:[{scale:{setScalar(){}}}]};orb={position:{}}
for(let fps of [10,30,60])for(let energy of [0,.75,1]){
 ms=0;p.energy=energy;restart();let states=new Set(),gap=1000,limited=0
 for(let i=0;i<fps*90;i++){
  ms+=1000/fps
  let a=[base.x,base.y]
  moveBase(1/fps,ms,{pitch:0,yaw:0,gaze:0},robot,[])
  let b=[base.x,base.y]
  assert(clear(a,b,hard))
  gap=Math.min(gap,...posts.map(c=>distance(c,b)-hard))
  states.add(phase)
  if(i%10===0){
   let d=backRoom()
   if(d<180)limited++
   assert(clear(b,[b[0]+d*Math.cos(base.heading),b[1]+d*Math.sin(base.heading)],hard))
  }
 }
 console.log(fps,energy,gap.toFixed(2),limited,states.has('Look at me!'))
 assert(states.has('Look at me!')&&states.has('Investigating'))
}
`)
