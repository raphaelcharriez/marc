const {chromium}=require('../../../lab/node_modules/playwright-core'),fs=require('fs');
(async()=>{let b=await chromium.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',args:['--enable-unsafe-swiftshader']});try{let p=await b.newPage({viewport:{width:1100,height:940}});p.setDefaultTimeout(5000);p.on('pageerror',e=>console.log(e.message.slice(0,150)));await p.goto('file://'+process.cwd()+'/Lift.html');await p.waitForSelector('dd');await p.click('#play');await p.screenshot({path:'/tmp/lift92.png'});
for(let i=0;i<6;i++){await p.locator('nav button').nth(i).click();console.log(await p.locator('h2').innerText())
await p.selectOption('#surface',{index:1});await p.selectOption('#surface',{index:0});}}finally{await b.close()}})()
