const {chromium}=require('../../../lab/node_modules/playwright-core');
(async()=>{let b=await chromium.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',args:['--enable-unsafe-swiftshader']})
try{let p=await b.newPage({viewport:{width:1280,height:880}})
p.on('pageerror',e=>console.log(e.message));p.on('console',e=>{if(e.type()==='error')console.log(e.text().slice(0,150))})
await p.goto('file://'+process.cwd()+'/Marc-Social.html');await p.waitForSelector('#err',{state:'hidden',timeout:10000})
await p.click('#camera');await p.click('#play');await p.waitForTimeout(300)
let box=await p.locator('#view').boundingBox(),x=box.x+box.width/2,y=box.y+box.height*.39
let wait=ms=>p.waitForTimeout(ms),say=async()=>{await wait(250);console.log(await p.innerText('#reaction'))}
y=box.y+box.height*.395
await p.click('#sound')
for(let [dx,dy,move,delay] of [[0,0,0,20],[36,0,0,730],[-70,-53,130,100],[-75,33,155,150],[0,0,0,2800]]){
 await p.click('#modes button:text-is("Auto")')
 await p.mouse.move(x+dx,y+dy);await p.mouse.down()
 if(move)await p.mouse.move(x+dx+move,y+dy,{steps:14})
 await wait(delay);await say();await p.mouse.up()
}
await p.click('#modes button:text-is("Auto")')
for(let i=0;i<5;i++)await p.mouse.click(x,y)
await say();await p.screenshot({path:'/private/tmp/offended.png'})
await p.click('#sorry',{timeout:1500});await say();await wait(1500);await say()
let mobile=await b.newPage({viewport:{width:390,height:844},hasTouch:true,isMobile:true})
await mobile.goto('file://'+process.cwd()+'/Marc-Social.html')
await mobile.waitForSelector('#err',{state:'hidden'})
await mobile.click('#camera');await mobile.waitForTimeout(300)
let r=await mobile.locator('#view').boundingBox()
for(let i=0;i<5;i++)await mobile.touchscreen.tap(r.x+r.width/2,r.y+r.height*.4)
await mobile.waitForTimeout(220)
console.log('mobile',await mobile.innerText('#reaction'))
await mobile.click("#sorry"); await mobile.waitForTimeout(1600)
console.log('released',await mobile.innerText('#reaction'))
}finally{await b.close()}})()
