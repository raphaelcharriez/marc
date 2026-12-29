const {chromium}=require('../../../lab/node_modules/playwright-core');
(async()=>{let b=await chromium.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',args:['--enable-unsafe-swiftshader']})
try{let p=await b.newPage({viewport:{width:1280,height:880}})
p.on('pageerror',e=>console.log(e.message));p.on('console',e=>{if(e.type()==='error')console.log(e.text().slice(0,150))})
await p.goto('file://'+process.cwd()+'/Marc-Roll.html');await p.waitForSelector('#err',{state:'hidden',timeout:10000})
await p.click('#camera');await p.click('#play');await p.waitForTimeout(300)
let box=await p.locator('#view').boundingBox(),x=box.x+box.width/2,y=box.y+box.height*.39
let wait=ms=>p.waitForTimeout(ms),say=async()=>{await wait(250);console.log(await p.innerText('#reaction'))}
y=box.y+box.height*.395
async function test(p,label){
 let box=await p.locator('#view').boundingBox(),x=box.x+box.width/2,y=box.y+box.height*.39
 let tap=()=>label==='desktop'?p.mouse.click(x,y):p.touchscreen.tap(x,y)
 let state=async()=>console.log(label,await p.innerText('#reaction'),await p.innerText('#travel'))
 for(let i=0;i<5;i++)await tap()
 await wait(1900);await state();await p.screenshot({path:'/private/tmp/away'+label+'.png'})
 await p.click('#sorry',{timeout:2000});await wait(600);await state()
 await wait(1500);await state();await tap();await wait(220);await state()
 await wait(3900);await state()
}
let m=await b.newPage({viewport:{width:390,height:844},hasTouch:true,isMobile:true})
await m.goto('file://'+process.cwd()+'/Marc-Roll.html');await m.waitForSelector('#err',{state:'hidden'});await m.click('#camera');await m.waitForTimeout(300)
await Promise.all([test(m,'phone'),test(p,'desktop')])
}finally{await b.close()}})()
