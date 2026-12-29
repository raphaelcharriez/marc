const fs=require('fs'),assert=require('assert')
let ms=0,store={},performance={now:()=>ms},$=x=>store[x]??={querySelectorAll:()=>[]}
let p={energy:.75,shy:.15,curiosity:.6},clamp=(x,l,h)=>Math.max(l,Math.min(h,x)),grudge=0,sorry=0,travel=0,touch=null,previousTap=-Infinity
const robot={rotation:{},position:{set(x,y){this.x=x;this.y=y}}}
eval(fs.readFileSync('roam.js','utf8')+`
guide={position:{set(){}},children:[{scale:{setScalar(){}}}]};orb={position:{}}
for(let fps of [10,30,60]){
 ms=0;restart();let states=new Set()
 for(let i=0;i<fps*55;i++){
  ms+=1000/fps
  moveBase(1/fps,ms,{pitch:0,yaw:0,gaze:0},robot,[])
  states.add(phase)
  assert(Math.hypot(base.x,base.y)<300)
 }
 console.log(fps,[...states])
 assert(states.has('Look at me!'))
 let start=[base.x,base.y,base.heading]
 grudge=1;travel=180;moveBase(.05,ms,{},robot,[])
 assert(Math.abs(Math.hypot(robot.position.x-start[0],robot.position.y-start[1])-180)<.001)
 assert.deepStrictEqual([base.x,base.y,base.heading],start)
 grudge=travel=0
}
`)
