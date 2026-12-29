import loadMujoco from './engine/node_modules/@mujoco/mujoco/mujoco.js'
import fs from 'node:fs'
let bank=JSON.parse(fs.readFileSync('policies.json'))
let clips=JSON.parse(fs.readFileSync('../clips.json'))
let js=fs.readFileSync('evolve.js','utf8').split('function dist')[0].split('const M=')[1].replace('MODEL_XML',fs.readFileSync('../v1.xml','utf8').trim()).replace("Uint8Array.from(atob('BINARY64'),c=>c.charCodeAt(0))","fs.readFileSync('engine/node_modules/@mujoco/mujoco/mujoco.wasm')")
let sim=await eval('(async()=>{const M='+js+';return simulate})()')
let n=0,max=0;for(let c of clips.slice(0,6))for(let i=0;i<2;i++){let r=sim(bank[c.id],i);if(!r)throw Error('screen fail');n++;max=Math.max(max,...r.stats.map((v,j)=>Math.abs(v-c.stats[i][j])))}
console.log(n,max)
