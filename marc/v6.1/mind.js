const desktop=location.origin==='http://127.0.0.1:17851'
let notes=[],historyTurns=[],waiting=0,serial=0,watchdog,lastInteraction=performance.now(),nextNudge=65000
function recall(){
 try{let data=JSON.parse(localStorage.getItem('marc.notes')||'[]')
 if(Array.isArray(data))notes=data.filter(n=>typeof n==='string').slice(0,10)}catch{}
 renderNotes()
}
function renderNotes(){
 $('notes').replaceChildren()
 for(let [index,note] of notes.entries()){
  let row=document.createElement('div');row.className='row spread'
  let label=document.createElement('span');label.textContent=note
  let b=document.createElement('button');b.textContent='Remove';b.onclick=()=>{notes.splice(index,1);clearContext();persistNotes()}
  row.append(label,b);$('notes').append(row)
 }
 if(!notes.length)$('notes').textContent='No saved notes yet.'
}
function persistNotes(){
 renderNotes()
 try{localStorage.setItem('marc.notes',JSON.stringify(notes));return true}
 catch{statusText('Storage unavailable. Changes are temporary.');return false}
}
function clearContext(){pendingText='';$('transcript').textContent='';waiting=0;historyTurns=[];clearTimeout(watchdog);$('busy').hidden=true}
function forgetAll(){clearContext();notes=[];persistNotes();$('line').value='';$('feedback').textContent='';$('msg').textContent=''}
function learn(s){
 const pref=s.match(/^(?:please )?(?:be|act)(?: a little)? (more|less) (playful|curious|shy|energetic)$/i)
 if(pref){
  const key={playful:"play",curious:"curiosity",shy:"shy",energetic:"energy"}[pref[2].toLowerCase()]
  p[key]=Math.round(clamp(p[key]+(pref[1].toLowerCase()==="more"?.1:-.1),0,1)*100)/100
  $(key).value=p[key];save();reply("Happy","Okay, I’ll be "+pref[1]+" "+pref[2]+".");return true
 }
 const m=s.match(/^remember(?: that)?\s+(.+)/i)
 if(m){
  if(m[1].length>120){reply('Curious','Can you shorten that to 120 characters?');return true}
  if(notes.length>=10){reply('Curious','My ten slots are full. Remove a note in Controls first.');return true}
  if(!notes.includes(m[1]))notes.push(m[1])
  reply('Happy',persistNotes()?'I saved that on this device.':'I can only remember that for this session.');return true
 }
 const recallQuery=s.match(/^(?:what do you remember about|what did i (?:name|call)|what is the name of) (?:my |the )?(.+)/i)
 if(recallQuery){
  let found=notes.slice().reverse().find(n=>n.toLowerCase().includes(recallQuery[1].toLowerCase()))
  if(found){reply('Happy','You told me, “'+found+'”');return true}
 }
 if(/^(what do you remember|show (my )?(notes|memories))$/i.test(s)){
  settings(true);$('notes').scrollIntoView();statusText('Here are my saved notes.');return true
 }
 return false
}
function finish(id,value){
 if(!waiting||waiting!==id)return
 waiting=0;clearTimeout(watchdog);$('busy').hidden=true
 if(!value||typeof value.text!=='string'||!value.text.trim()||!Object.hasOwn(moods,value.mood)){
  offline++;report('Core unavailable. Next question retries.')
  let original=pendingText;pendingText=''
  answer(original,true)
  statusText('Offline · '+$('msg').textContent);return
 }
 let text=value.text.trim().split(/(?<=[.!?]) +/).slice(0,2).join(" ").slice(0,400)
 // Drop full earlier answers when a small local model echoes them verbatim.
 for(const h of historyTurns){
  if(h.marc.length>=32&&text.includes(h.marc)&&text!==h.marc)text=text.replace(h.marc,'').trim()||text
 }
 historyTurns.push({you:pendingText,marc:text});historyTurns=historyTurns.slice(-4)
 reply(value.mood,text)
}
let eventId='',requests=0,replies=0,offline=0
function report(label){
 $('activity').textContent=requests+' sent · '+replies+' replies · '+offline+' fallbacks · '+label
}
function completeEvent(id,event){
 if(!waiting||waiting!==id)return
 if(event?.id!==eventId||event?.version!==1||event?.kind!=='conversation.reply')return finish(id,null)
 replies++;report(event.elapsed+' ms on Core')
 finish(id,event.reply)
}
if(phone){
 $('pairing').hidden=false;$('pairing').style.display='flex'
 for(const key of ['pair','unpair'])$(key).onclick=()=>{
  $('ai').checked=false;clearContext();Handset.request(key,'')
 }
}
let pendingText=''
async function think(s){
 if(waiting){statusText('One moment, I’m still thinking.');return}
 pendingText=s;waiting=++serial
 let id=waiting
 let data=JSON.stringify({name:nickname,explicitNotes:notes,traits:{energy:p.energy,playfulness:p.play,curiosity:p.curiosity,shyness:p.shy},recent:historyTurns.map(x=>({you:x.you.slice(0,160),marc:x.marc.slice(0,210)})),latest:s.slice(0,300)})
 eventId=crypto.randomUUID()
 data=JSON.stringify({id:eventId,version:1,robot:'marc',kind:'conversation.request',status:phone&&$('attach').checked?sample():undefined,payload:JSON.parse(data)})
 requests++;report('Waiting for Core')
 playClip('Curious');$('busy').hidden=false;statusText('Thinking…')
 watchdog=setTimeout(()=>finish(id,null),34000)
 if(phone){Handset.request('brain',JSON.stringify({id,data}));return}
 try{
 let r=await fetch('/events',{method:'POST',headers:{'Content-Type':'application/json','X-Marc-Local':'1'},body:data})
 completeEvent(id,r.ok?await r.json():null)
 }catch{finish(id,null)}
}
$('ai').checked=desktop
$('ai').disabled=!desktop&&!phone
$('ai').onchange=()=>{clearContext();statusText($('ai').checked?'Local AI on.':'Scripted mode.')}
$('fresh').onclick=()=>{clearContext();statusText('Conversation cleared. Saved notes kept.')}
$('busy').onclick=()=>{clearContext();statusText('Reply dismissed. Conversation cleared.')}
$('link').textContent=desktop?'Mac AI · local model':phone?'Core · Wi-Fi profile or USB bridge':'Scripted preview · launch Start Marc.command on the Mac to use AI.'
function resetAttention(){lastInteraction=performance.now();nextNudge=50000+Math.random()*60000}
for(let name of ['pointerdown','keydown','visibilitychange'])document.addEventListener(name,resetAttention)
function consider(ms){
 if(!$('nudge').checked||document.hidden||waiting||touch||grudge||sorry||ms-lastInteraction<nextNudge)return
 resetAttention()
 let prompts=[['Curious','What made you smile today?'],['Happy','Want to see my tiny dance?'],['Giggle','I’ve been practicing my serious face. How did I do?']]
 if(nickname)prompts.push(['Happy','How’s it going, '+nickname+'?'])
 reply(...prompts[Math.floor(Math.random()*prompts.length)])
}
recall()

function currentMood(){return grudge?'Sulk':sorry?'Forgiving':touch?.action||touch?.kind||clip}
function sample(){return {mood:clip,notes:notes.length}}
if(phone){
 $('health').hidden=false
 $('snapshot').onclick=()=>{
  $('snapshot').disabled=true;$('result').textContent='Sending…'
  Handset.request('brain','snapshot:'+JSON.stringify({id:0,data:JSON.stringify({version:1,robot:'marc',kind:'status.snapshot',status:sample()})}))
 }
}
const channel=desktop?new BroadcastChannel('marc-monitor'):null
let prev=''
function signalMood(force=false){
 if(!channel)return
 let val=currentMood()
 if(force||val!==prev){channel.postMessage({mood:val});prev=val}
}
if(channel){
 channel.onmessage=e=>{if(e.data==='check')signalMood(true)}
 window.addEventListener('storage',e=>{
  if(e.key==='marc.notes'){clearContext();recall()}
  if(e.key==='marc5'){let v=JSON.parse(e.newValue||'{}');for(let k of ['energy','play','curiosity','shy'])if(Number.isFinite(v.traits?.[k])){p[k]=v.traits[k];$(k).value=p[k]}}
 })
}
