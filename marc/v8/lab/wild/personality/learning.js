const bank=POLICIES
FEATURES
let worker,busy=false
const scope=$('#scope'),train=$('#train'),info=$('#info')
function brief(){
 const loved=clips.filter((c,i)=>entry(i).rating==='Love'),fun=clips.filter((c,i)=>entry(i).rating==='Funny'),selected=entry().rating==='Love'||(!loved.length&&entry().rating==='Funny')
 $('#summary').textContent=loved.length+' loved · '+fun.length+' funny · '+clips.filter((c,i)=>entry(i).rating==='Pass').length+' passed'
 scope.options[1].disabled=!selected
 if(!selected)scope.selectedIndex=0
 train.disabled=busy||!(loved.length+fun.length)
 $('#tip').textContent=(!fun.length&&!loved.length)?'Rate a move ❤️ or 😂 to start.':selected?'Choose this move or mix your favorites.':'Love this move to use it as a parent.'
 $('#lineage').textContent=clips[task].parents?'Generated from '+clips[task].parents.map(n=>'#'+n).join(' + '):''
}
function keep(){
 try{localStorage.setItem(genKey,JSON.stringify(clips.slice(original)));genSaved=true;status();return true}
 catch{genSaved=false;status();info.textContent='Browser storage full. Export your library before closing.';return false}
}
function complete(){busy=false;$('#import').disabled=false;train.textContent='Generate moves';brief()}
function fail(msg){info.textContent=msg;worker?.terminate();worker=null;complete()}
train.onclick=()=>{
 if(busy)return
 busy=true;train.disabled=true;$('#import').disabled=true
 info.textContent='Loading local physics engine…'
 try{
 if(!worker){
 const url=URL.createObjectURL(new Blob([Uint8Array.from(atob('WORKER64'),x=>x.charCodeAt(0))],{type:'text/javascript'}))
 worker=new Worker(url);worker.onerror=e=>fail('Physics engine error. Try desktop Chrome. '+e.message)
 worker.onmessage=({data:d})=>{
 if(d.error)return fail(d.error)
 if(d.progress!=null){info.textContent='Testing '+d.progress+' of 72 variations · wood + mat';return}
 if(!d.picks.length){info.textContent='No distinct matches passed this batch. Try a different variation level.';complete();return}
 let start=clips.length
 for(let c of d.picks){
 let cid;do{cid=10000+crypto.getRandomValues(new Uint32Array(1))[0]%9000000}while(clips.some(c=>c.id===cid))
 let parentIndex=clips.findIndex(r=>r.id===c.parents[0])
 let preview=entry(parentIndex).emotion||suggest[parentIndex]||clips[parentIndex].preview||'Neutral'
 clips.push({id:cid,frames:c.frames,stats:c.stats,parents:c.parents,p:c.p,preview})
 }
 info.textContent=d.pass+' of 72 passed both surfaces. '+d.picks.length+' new moves added. Rate them to shape the next batch.'
 let saved=keep();clearFilters();$('#origin').selectedIndex=1;go(start);if(!playing)toggle();complete()
 if(!saved)$('#saved').textContent='Export before closing'
 }}
 let pool=clips.map((c,i)=>({id:c.id,x:features(c.stats,c.frames),p:c.p||bank[c.id],vote:({Love:1,Funny:.55,Pass:-1})[entry(i).rating]||0}))
 worker.postMessage({pool,target:scope.selectedIndex?id():null,scale:+$('#spread').value})
 }catch(e){fail('Could not start generation. '+e.message)}
}
function valid(c){
 const nums=(a,n)=>Array.isArray(a)&&a.length===n&&a.every(v=>Number.isFinite(v)&&Math.abs(v)<1e7)
 const pair=(a,f)=>Array.isArray(a)&&a.length===2&&a.every(f)
 return Number.isSafeInteger(c.id)&&c.id>=10000&&nums(c.p,57)&&c.p[56]>=.06&&c.p[56]<=.34&&Object.hasOwn(palette,c.preview)&&Array.isArray(c.parents)&&[1,2].includes(c.parents.length)&&c.parents.every(Number.isSafeInteger)&&pair(c.frames,f=>Array.isArray(f)&&f.length===150&&f.every(r=>nums(r,13)))&&pair(c.stats,s=>nums(s,16))
}
