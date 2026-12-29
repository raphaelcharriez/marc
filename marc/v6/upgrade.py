from pathlib import Path
a=Path('app/src/main')
p=a/'AndroidManifest.xml'
p.write_text(p.read_text().replace('versionCode="2"','versionCode="3"').replace('5.1-preview','6.0-preview'))
p=a/'java/dev/marc/face/Marc.java'
s=p.read_text().replace('    private void ask(String envelope){',Path('pairing.java.txt').read_text()+'''    private void ask(String envelope){
        final String profile=getPreferences(MODE_PRIVATE).getString("core",null);''')
s=s.replace('c=(java.net.HttpURLConnection)new java.net.URL("http://127.0.0.1:17851/reply").openConnection(java.net.Proxy.NO_PROXY);','c=endpoint(profile);')
s=s.replace('case "brain":','''case "pair":
                        startActivityForResult(new Intent(Intent.ACTION_OPEN_DOCUMENT).addCategory(Intent.CATEGORY_OPENABLE).setType("*/*"),13);
                        break;
                    case "unpair":
                        getPreferences(MODE_PRIVATE).edit().remove("core").apply();message("Wi-Fi profile removed.");break;
                    case "brain":''')
s=s.replace('if(code==10){','if(code==13){importProfile(data);return;}\n        if(code==10){')
p.write_text(s)
p=Path('face.template');s=p.read_text().replace('5.1 · Companion','6.0 · Robot Core').replace('Local AI','Robot Core')
s=s.replace('<h2>Phone services</h2>','''<h2>Robot Core activity</h2><p id="activity">No AI requests this session.</p>
<div class="row" id="pairing" hidden style="display:none"><button id="pair">Import Wi-Fi profile</button><button id="unpair">Disconnect Wi-Fi</button></div>
<p>Import only a private profile created on your Mac. Importing switches AI off until you enable it again. Forget me clears personal memory separately.</p>
<h2>Phone services</h2>''')
s=s.replace("function answer(raw){","function answer(raw,localOnly=false){").replace("if($('ai').checked&&!Object.keys", "if(!localOnly&&$('ai').checked&&!Object.keys")
s=s.replace("if(type==='model'){let r=JSON.parse(value);finish(r.id,r.reply);return}","if(type==='model'){let r=JSON.parse(value);completeEvent(r.id,r.reply);return}")
s=s.replace("if(!$('settings').hidden||ms-last<24)return","if(document.hidden||!$('settings').hidden||ms-last<(clip==='Idle'&&!touch&&!grudge&&!sorry?65:32))return")
s=s.replace("if(/laugh|joke|giggle/i.test(s))","if(/laugh|joke|giggle/i.test(s))")
p.write_text(s)
p=Path('mind.js');s=p.read_text().replace('let pendingText=', '''let eventId='',requests=0,replies=0,offline=0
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
let pendingText=''')
s=s.replace("playClip('Curious');statusText('I couldn’t reach my local brain. Check the Mac link or switch AI off.');return","""offline++;report('Core unavailable. Next question retries.')
  let original=pendingText;pendingText=''
  answer(original,true)
  statusText('Offline · '+$('msg').textContent);return""")
s=s.replace("playClip('Curious');$('busy')","""eventId=crypto.randomUUID()
 data=JSON.stringify({id:eventId,version:1,robot:'marc',kind:'conversation.request',payload:JSON.parse(data)})
 requests++;report('Waiting for Core')
 playClip('Curious');$('busy')""")
s=s.replace("fetch('/reply'","fetch('/events'").replace("finish(id,r.ok?","completeEvent(id,r.ok?").replace("Optional Mac AI · requires the local bridge","Core · Wi-Fi profile or USB bridge")
p.write_text(s)
