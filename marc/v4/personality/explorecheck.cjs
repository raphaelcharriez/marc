const {chromium}=require('../../../lab/node_modules/playwright-core');
(async()=>{let b=await chromium.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',args:['--enable-unsafe-swiftshader']})
try{let p=await b.newPage({viewport:{width:1280,height:880}})
p.on('pageerror',e=>console.log(e.message));p.on('console',e=>{if(e.type()==='error')console.log(e.text().slice(0,150))})
await p.goto('file://'+process.cwd()+'/Marc-Explore.html');await p.waitForSelector('#err',{state:'hidden',timeout:10000})
await p.waitForTimeout(250)
async function trial(p,desktop){
 const wait=t=>p.waitForTimeout(t),read=async()=>console.log(desktop,await p.innerText('#activity'),await p.innerText('#travel'))
 let z=await p.locator('#view').boundingBox()
 await wait(3100);await read()
 if(desktop)await p.screenshot({path:'/private/tmp/marcExplore.png'})
 await p.click('text=Follow',{timeout:2000})
 let x=z.x+z.width*.27,y=z.y+z.height*.64
 if(desktop)await p.mouse.move(x,y);else await p.touchscreen.tap(x,y)
 await wait(2800);await read()
 await p.click('text=Come here');await wait(4900);await read()
 await p.click('#camera');await wait(350)
 for(let i=0;i<5;i++){
  let xy=[z.x+z.width*.5,z.y+z.height*.39]
  if(desktop)await p.mouse.click(...xy);else await p.touchscreen.tap(...xy)
 }
 await wait(2000);await read();await p.click('#sorry',{timeout:1400});await wait(5200);await read()
}
let m=await b.newPage({viewport:{width:390,height:844},hasTouch:true,isMobile:true})
await m.goto('file://'+process.cwd()+'/Marc-Explore.html');await m.waitForSelector('#err',{state:'hidden'})
await Promise.all([trial(p,true),trial(m,false)])
}finally{await b.close()}})()
