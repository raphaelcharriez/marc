const {chromium}=require('../../../lab/node_modules/playwright-core');
(async()=>{let b=await chromium.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',args:['--enable-unsafe-swiftshader']})
try{let p=await b.newPage({viewport:{width:1280,height:880}})
p.on('pageerror',e=>console.log(e.message));p.on('console',e=>{if(e.type()==='error')console.log(e.text().slice(0,150))})
await p.goto('file://'+process.cwd()+'/Marc-Roll.html');await p.waitForSelector('#err',{state:'hidden',timeout:10000})
await p.waitForTimeout(300)
let box=await p.locator('#view').boundingBox(),x=box.x+box.width/2,y=box.y+box.height*.39
let wait=ms=>p.waitForTimeout(ms),say=async()=>{await wait(250);console.log(await p.innerText('#reaction'))}
y=box.y+box.height*.395
for(let i=0;i<5;i++)await p.mouse.click(x,y)
await say()
await wait(2200);console.log(await p.innerText('#travel'));await p.screenshot({path:'Away.png'});await wait(15800);await say()
await wait(16800);await say();console.log(await p.innerText('#travel'));console.log('apology disabled',await p.isDisabled('#sorry'))
}finally{await b.close()}})()
