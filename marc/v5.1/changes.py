from pathlib import Path
f=Path('face.template')
s=f.read_text().replace("default-src 'none';","default-src 'none'; connect-src 'self';").replace('5.0 · Phone preview','5.1 · Companion').replace('maxlength="100"','maxlength="300"')
s=s.replace('</style>','''#notes{color:#c8c6d7;overflow-wrap:anywhere;padding:10px 0}#notes>div{padding:6px;border-bottom:1px solid #333}#busy{position:fixed;right:5%;top:5%}#msg{font-size:clamp(14px,2.1vh,19px);top:2%;line-height:1.25;overflow:auto;max-height:20vh}input{accent-color:#ffb74c}#transcript{white-space:pre-line;overflow-wrap:anywhere}
</style>''').replace('<section id="settings"', '<button id="busy" hidden>Cancel</button><section id="settings"')
s=s.replace('<h2>Talk to Marc</h2>','''<h2>Talk to Marc</h2><div class="row spread"><label><input id="ai" type="checkbox">Local AI</label><small id="link"></small></div>
<p>With AI on, your message, the last four exchanges, name, notes and traits go to the local Mac helper. No cloud AI. Use “Remember that…” to save a note.</p>''')
s=s.replace('<h2>Phone services</h2>', '''<h2>Memory</h2><label>Occasional conversation starters<input type="checkbox" id="nudge"></label><div id="notes"></div>
<details><summary>Recent conversation</summary><p id="transcript"></p></details><button id="fresh">Clear conversation</button><h2>Phone services</h2>''')
s=s.replace('Only your chosen name and personality sliders are saved here. No conversation history.', 'Your name, notes and sliders stay on this device. Recent chat lasts until closed or cleared.').replace('/*EYES*/','/*EYES*/\n/*MIND*/')
s=s.replace("if(!s)return","if(!s)return\n resetAttention();if(learn(s))return").replace("if(/laugh|joke", """if($('ai').checked&&!Object.keys(moods).some(k=>k.toLowerCase()===s.toLowerCase()))return think(s)
 if(/laugh|joke""").replace("if(type==='text')","if(type==='model'){let r=JSON.parse(value);finish(r.id,r.reply);return}\n if(type==='text')")
s=s.replace("nickname='';Object.assign","nickname='';forgetAll();Object.assign").replace("Name cleared and personality reset.","Name, notes and chat cleared. Personality reset.").replace("if(open){touch=null;", "if(open){$('transcript').textContent=historyTurns.map(h=>'You · '+h.you+'\\nMarc · '+h.marc).join('\\n\\n')||'No recent AI conversation.';touch=null;")
s=s.replace("let q=pose(clip,t,p);","consider(ms);let q=pose(clip,t,p);").replace("='',3500)","='',Math.max(3500,text.length*65))")
f.write_text(s)
f=Path('compose.py');f.write_text(f.read_text().replace(".replace('/*MOTION*/'",".replace('/*MIND*/',Path('mind.js').read_text()).replace('/*MOTION*/'"))
f=Path('app/src/main/AndroidManifest.xml');s=f.read_text().replace('versionCode="1"','versionCode="2"').replace('5.0-preview','5.1-preview').replace(' <uses-sdk',' <uses-permission android:name="android.permission.INTERNET"/>\n <uses-sdk').replace('<application ','<application android:networkSecurityConfig="@xml/network" ');f.write_text(s)
f=Path('app/src/main/res/xml/network.xml');f.parent.mkdir(exist_ok=True);f.write_text('<network-security-config><base-config cleartextTrafficPermitted="false"/><domain-config cleartextTrafficPermitted="true"><domain>127.0.0.1</domain></domain-config></network-security-config>')
f=Path('app/src/main/java/dev/marc/face/Marc.java')
s=f.read_text().replace('case "talk":','case "brain": ask(data);break;\n                    case "talk":')
s=s.replace('    public final class Controls', '''    private void ask(String envelope){
        new Thread(()->{
            java.net.HttpURLConnection c=null;
            JSONObject response=new JSONObject();
            try{
                JSONObject j=new JSONObject(envelope);
                response.put("id",j.getInt("id"));
                c=(java.net.HttpURLConnection)new java.net.URL("http://127.0.0.1:17851/reply").openConnection(java.net.Proxy.NO_PROXY);
                c.setInstanceFollowRedirects(false);
                c.setConnectTimeout(2500);c.setReadTimeout(31000);c.setDoOutput(true);
                c.setRequestProperty("X-Marc-Local","1");
                c.setRequestProperty("Content-Type","application/json");
                try(OutputStream out=c.getOutputStream()){out.write(j.getString("data").getBytes("UTF-8"));}
                try(InputStream in=c.getInputStream()){
                    ByteArrayOutputStream out=new ByteArrayOutputStream();
                    byte[] buf=new byte[1024];int n;
                    while((n=in.read(buf))!=-1&&out.size()<8192)out.write(buf,0,n);
                    response.put("reply",new JSONObject(out.toString("UTF-8")));
                }
            }catch(Exception ignored){}finally{if(c!=null)c.disconnect();}
            handler.post(()->{if(!isFinishing()&&!isDestroyed())send("model",response.toString());});
        },"MarcLocal").start();
    }
    public final class Controls''')
f.write_text(s)
