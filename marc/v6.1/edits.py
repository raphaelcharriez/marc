from pathlib import Path
f=Path('brain_server.py')
s=f.read_text().replace('import argparse','import telemetry\nimport argparse').replace('def handle(event,brain):','''def handle(event,brain,source='Mac'):
 if isinstance(event,dict) and event.get('kind')=='status.snapshot' and event.get('robot')=='marc' and event.get('version')==1:
  if not telemetry.update(event.get('status'),source):return 400,{}
  telemetry.record('Phone snapshot',source)
  return 200,{'kind':'status.ack'}''').replace("metric('inferences');start", """if 'status' in event:telemetry.update(event['status'],source)
  metric('inferences');start""").replace("metric('replies');metric", """telemetry.record('AI reply',source,duration,reply['mood'])
  metric('replies');metric""").replace("metric('errors');return","telemetry.record('Model unavailable',source);metric('errors');return").replace("  if self.path=='/stats':","""  if self.path in ['/dashboard','/Marc.png','/overview']:
   if self.path=='/overview':
    with lock:totals=dict(counts)
    return self.send(200,telemetry.snapshot(totals,slot.locked() if hasattr(slot,'locked') else totals.get('inferences',0)>totals.get('replies',0)+totals.get('errors',0)))
   if self.path=='/Marc.png':return self.send(200,(root/'Marc.png').read_bytes(),'image/png')
   return self.send(200,(root/'Dashboard.html').read_bytes(),'text/html')
  if self.path=='/stats':""").replace('self.send(*handle(event,self.server.brain))',"""source='Wi-Fi' if self.server.token else 'USB' if self.headers.get('X-Marc-Client')=='android' else 'Mac'
  self.send(*handle(event,self.server.brain,source))""")
f.write_text(s)
a=Path('app/src/main')
f=a/'AndroidManifest.xml'
f.write_text(f.read_text().replace('versionCode="3"','versionCode="4"').replace('6.0-preview','6.1-preview'))
f=a/'java/dev/marc/face/Marc.java'
s=f.read_text().replace('private void ask(String envelope){','''private void ask(String envelope){
        final boolean reportOnly=envelope.startsWith("snapshot:");
        final String request=reportOnly?envelope.substring(9):envelope;
        final Intent battery=registerReceiver(null,new IntentFilter(Intent.ACTION_BATTERY_CHANGED));''').replace('JSONObject j=new JSONObject(envelope);','JSONObject j=new JSONObject(request);').replace('c=endpoint(profile);','''JSONObject event=new JSONObject(j.getString("data"));
                if(reportOnly||event.has("status")){
                    JSONObject health=event.getJSONObject("status");
                    if(battery!=null){
                        int scale=battery.getIntExtra(BatteryManager.EXTRA_SCALE,0),level=battery.getIntExtra(BatteryManager.EXTRA_LEVEL,-1);
                        if(scale>0&&level>=0)health.put("battery",Math.round(level*100f/scale));
                        if(battery.hasExtra(BatteryManager.EXTRA_TEMPERATURE))health.put("temp",battery.getIntExtra(BatteryManager.EXTRA_TEMPERATURE,0)/10.0);
                        health.put("charging",battery.getIntExtra(BatteryManager.EXTRA_PLUGGED,0)!=0);
                    }
                    health.put("ble",checkSelfPermission(SCAN)==PackageManager.PERMISSION_GRANTED);
                }
                c=endpoint(profile);
                c.setRequestProperty("X-Marc-Client","android");''').replace('out.write(j.getString("data").getBytes','out.write(event.toString().getBytes').replace('send("model",response.toString())','send(reportOnly?"snapshot":"model",response.toString())')
f.write_text(s)
f=Path('face.template')
s=f.read_text().replace('6.0 · Robot Core','6.1 · Robot Core').replace('<p>Import only','''<div id="health" hidden><p>Share battery level, battery temperature, plugged state, nearby-device permission, current expression and note count. No note contents in a snapshot.</p><button id="snapshot">Send snapshot</button><label>Include with AI questions this session<input type="checkbox" id="attach"></label><small id="result"></small></div>
<p>Import only''').replace('if(type===\'model\')',"""if(type==='snapshot'){$('snapshot').disabled=false;$('result').textContent=JSON.parse(value).reply?.kind==='status.ack'?'Shared with Core.':'Snapshot failed. Check pairing.';return}
 if(type==='model')""").replace(" playClip(key);"," playClip(key);")
s=s.replace('if(!$(\'settings\').hidden||ms-last','if(!$(\'settings\').hidden||ms-last')
s=s.replace('react(q,ms,dt);eyes(q)','react(q,ms,dt);eyes(q);signalMood()')
f.write_text(s)
f=Path('mind.js')
s=f.read_text().replace("kind:'conversation.request',payload","kind:'conversation.request',status:phone&&$('attach').checked?sample():undefined,payload")
s+="""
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
"""
f.write_text(s)
