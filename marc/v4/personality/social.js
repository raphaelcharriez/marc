let grudge=0,sorry=0,ac,gain
function clearMood(){grudge=sorry=0;$('sorry').disabled=true;quiet()}
function quiet(){if(gain)gain.gain.setTargetAtTime(0,ac.currentTime,.08)}
$('sound').onclick=()=>{
 if(!ac){
  ac=new AudioContext();gain=ac.createGain();gain.gain.value=0;gain.connect(ac.destination)
  let tone=ac.createOscillator(),v=ac.createGain(),flutter=ac.createOscillator(),mod=ac.createGain()
  tone.type='triangle';tone.frequency.value=109;flutter.frequency.value=24;mod.gain.value=.42;v.gain.value=.52
  flutter.connect(mod).connect(v.gain);tone.connect(v).connect(gain);tone.start();flutter.start()
 }
 ac.resume();let on=$('sound').classList.toggle('on');$('sound').textContent=on?'Purr on':'Purr off';if(!on)quiet()
}
document.addEventListener('visibilitychange',()=>{if(document.hidden)quiet()})
$('sorry').onclick=()=>{grudge=0;sorry=performance.now();previousTap=-Infinity;count=0;touch=null;$('sorry').disabled=true}
function special(q,ms){
 let r=touch,kind='',age=0,a=1,x=0
 if(grudge){
  age=(ms-grudge)/1000
  if(age>=30){clearMood();selectHint();return false}
  kind='sulk';a=Math.min(1,age*5,(30-age)/4)
 }else if(sorry){
  age=(ms-sorry)/1000
  if(age>=3.5){sorry=0;selectHint();return false}
  kind='forgive';a=Math.min(1,(3.5-age)*1.5)
 }else if(r&&r.auto){
  age=Math.max(0,(ms-r.born)/1000);x=2*r.u-1
  if(!r.released){
   if(r.cover)r.action='peek'
   else if(r.stroke>.17)r.action='pet'
   else if(r.travel>.32)r.action='tickle'
   else if(age>2.6)r.action='nap'
   else if(age>.59&&r.eye)r.action='peek'
  }
  kind=r.action
  a=Math.min(1,age*9,r.released?1-(ms-r.released)/500:1)
  if(a<=0&&r.released){touch=null;selectHint();quiet();return true}
 }
 if(gain)gain.gain.setTargetAtTime(kind==='pet'&&$('sound').classList.contains('on')&&!document.hidden?.09*a:0,ac.currentTime,.06)
 if(!kind)return false
 let h=1,yaw=0,pitch=0,look=0,c=0,tilt=0,asym=0,color=[255,176,95],label=''
 let wave=Math.sin(age*12),pulse=Math.sin(age*3)
 switch(kind){
 case 'boop':q.cross=a*Math.min(1,age*8);h=1.18;pitch=-3*Math.sin(age*7)*Math.exp(-age*2);label='Boop!';break
 case 'pet':h=.13;c=.8;yaw=x*9;pitch=-2+.65*pulse;color=[255,148,184];label='Purrrrr…';break
 case 'peek':h=.53;asym=.76*(x>0?-1:1);look=x>0?-1.8:1.8;yaw=look*7;pitch=-2;label='I can still see you.';break
 case 'tickle':h=.24;c=1;yaw=wave*9;pitch=3.2*Math.sin(age*16);label='Hee hee!';break
 case 'nap':h=.08;pitch=3.8+.55*Math.sin(age*2);yaw=12*x;color=[124,104,204];label='Zzz…';break
 case 'sulk':{
  let soften=Math.min(1,age/24)
  yaw=-23+soften*13;look=age>17?1.55*Math.max(0,Math.sin(age*2)):-1.5;pitch=-2+3*soften
  h=.34+.46*soften;tilt=-.57*(1-soften);color=[255,45+100*soften,35]
  label=(age<17?'Ignoring you':'Sneaking a peek')+' · '+Math.ceil(30-age)+'s';break}
 case 'forgive':yaw=-21*Math.exp(-age*1.6);look=1.6*Math.exp(-age*2);h=.42+.52*Math.min(1,age);pitch=2*Math.sin(age*6)*Math.exp(-age*.6);tilt=-.36*Math.exp(-age*2);label=age<1.4?'Really?':'Okay, friends again.';color=[255,151,149];break
 }
 let goal={height:h,width:1,curve:c,asym,tilt,yaw,pitch,gaze:look,up:0,heart:0}
 for(let k in goal)q[k]+=(goal[k]-q[k])*a
 if(!p.lock)q.rgb=q.rgb.map((v,i)=>Math.round(v+(color[i]*p.light-v)*a))
 if($('reaction').textContent!==label)$('reaction').textContent=label
 return true
}
