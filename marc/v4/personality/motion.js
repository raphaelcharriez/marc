// Marc 4.2. Pure, deterministic sampler. Time in seconds, angles in degrees.
const moods={
 Happy:['#ffb338',2.6],Giggle:['#ff953e',2],Curious:['#55dcca',3.2],Love:['#ff709e',3.4],
 Sleepy:['#aba0ff',4.6],Surprise:['#ffe570',2.2],Sad:['#72bfff',3.6],Excited:['#ff825b',2.6],
 Sneeze:['#90e5ef',2.4],Yawn:['#ab99ff',4.4],Dance:['#ed81ff',4],Idle:['#ffb948',6]}
const clamp=(v,l,h)=>Math.max(l,Math.min(h,v))
function pose(name,t,p){
 let {energy:E,play:P,curiosity:C,shy:S,intensity:I}=p
 let dur=moods[name][1],f=t/dur,b=(c,w)=>Math.exp(-(((t-c)/w)**2)),sin=Math.sin
 let a=name==='Idle'?0:clamp(Math.min(f*6,(1-f)*5),0,1)
 a=a*a*(3-2*a)*I
 let pitch=0,yaw=0,gaze=0,up=0,h=1,curve=0,tilt=0,asym=0,heart=0,w=1,pulse=0
 switch(name){
 case 'Giggle':
 pulse=b(.65,.10)+.79*b(.96,.095)+.48*b(1.25,.10)
 pitch=3.7*pulse-1.4*b(.35,.14)-.65*b(1.56,.18);yaw=-5*b(.5,.29)+4*b(1.22,.41)
 h=1-.92*Math.min(1,pulse*1.4);curve=.85;break
 case 'Happy':curve=1;h=.32;yaw=6*sin(5*t);pitch=1.9*sin(6*t);break
 case 'Love':heart=1;pitch=2*b(1.7,.9);yaw=-5+3*sin(3*t);pulse=(1+sin(7*t))/2;break
 case 'Curious':yaw=(10+C*9)*(b(1.15,.8)-.55*b(2.4,.45));gaze=.8*sin(t*2);up=.4;asym=.55;pitch=-2+4*b(1.7,.55);break
 case 'Sleepy':h=.14+.35*b(1.75,.21);pitch=4*b(1.4,.95)+3*b(3.5,.65);yaw=-6;break
 case 'Surprise':pitch=-5*b(.46,.26)+1.8*b(.88,.3);h=1.39;w=1.42;up=.6;break
 case 'Sad':pitch=4;tilt=.43;h=.65;up=-.9;yaw=9;break
 case 'Excited':pitch=2.9*sin(13*t);yaw=7*sin(8*t);h=1.2;w=1.14;pulse=.5+.5*sin(13*t);break
 case 'Sneeze':pitch=-3*b(.8,.38)+5.8*b(1.18,.11)-1.6*b(1.45,.18);h=1-.95*b(1.16,.35);yaw=6*b(1.2,.23);break
 case 'Yawn':pitch=-4*b(1.9,.95)+2*b(3.4,.5);h=1-.94*b(2,1.2);curve=-.48;break
 case 'Dance':pitch=3*sin(4*Math.PI*t);yaw=17*sin(2*Math.PI*t);gaze=sin(2*Math.PI*t);curve=.7;h=.55;pulse=.5+.5*sin(4*Math.PI*t);break
 }
 let idle=(1-a)*Math.sin(Math.PI*f)**2*I,scan=sin(.79*t)*sin(.44*t),blink=name==='Idle'?(b(2.5,.075)+b(5.6,.08))*I:0
 let power=.65+.35*E+.18*P
 return {pitch:clamp(p.pitch+pitch*a*power+idle*.43*sin(t*2.3)+S*a*.7,-6,6),
 yaw:clamp(p.yaw+yaw*a*(.85+.3*P)+idle*scan*(2+6*C)+S*a*3,-25,25),
 gaze:clamp(p.gaze+gaze*a+idle*scan*.45,-1,1),up:up*a-S*.6*a,
 height:Math.max(.06,(1+(h-1)*a)*(1-.94*blink)*p.open),width:1+(w-1)*a,
 curve:curve*a,tilt:tilt*a,asym:asym*a,heart:heart*a,heartScale:1+.07*sin(7*t),
 rgb:[1,3,5].map((i,k)=>{let ch=x=>parseInt(x.slice(i,i+2),16)
 return Math.round((ch(p.color)+(ch(moods[name][0])-ch(p.color))*a*(1-p.lock))*p.light*(.83+.17*pulse))})}
}
