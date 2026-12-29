const fs=require('fs'),assert=require('assert')
eval(fs.readFileSync('motion.js','utf8')+`
const p={energy:.75,play:.65,curiosity:.6,shy:.15,intensity:1,pitch:0,yaw:0,gaze:0,open:1,light:1,lock:0,color:'#ffbf53',speed:1}
let cues={}
for(let [n,[,d]] of Object.entries(moods)){
 let frames=[]
 for(let i=0;i<=Math.round(d*50);i++){
 let q=pose(n,i/50,p)
 frames.push({ms:20*i,...q})
 for(let extreme of [-1,0,1]){
 let v=pose(n,i/50,{...p,pitch:6*extreme,yaw:25*extreme,energy:1,play:1})
 assert(Math.abs(v.pitch)<=6&&Math.abs(v.yaw)<=25&&v.rgb.every(x=>x>=0&&x<=255))
 assert(Object.values(v).flat().every(Number.isFinite))
 }
 }
 let last=frames.at(-1)
 for(let k of ['pitch','yaw','height','width','gaze','up','heart','curve'])assert(Math.abs(frames[0][k]-last[k])<.001,n+k)
 cues[n]={schema:'marc.pose.1',name:n,parameters:p,frames}
}
fs.writeFileSync('cues.json',JSON.stringify(cues,(k,v)=>typeof v==='number'?+v.toFixed(4):v))
console.log(Object.keys(cues).length,'cue checks passed')
`)
