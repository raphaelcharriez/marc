const {chromium}=require('../../lab/node_modules/playwright-core'),assert=require('assert')
;(async()=>{
let b=await chromium.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',args:['--enable-unsafe-swiftshader']})
try{
let page=await b.newPage({viewport:{width:915,height:412},hasTouch:true,isMobile:true}),errors=[]
page.on('pageerror',e=>{if(errors.length<2)console.log(e.message);errors.push(e)})
page.setDefaultTimeout(2500)
await page.goto('file://'+process.cwd()+'/Marc-Face.html')
let tap=()=>page.touchscreen.tap(457,203),wait=ms=>page.waitForTimeout(ms)
await wait(300);await page.screenshot({path:'Preview.png'})
await tap();await wait(180);assert.equal(await page.innerText('#reaction'),'Boop!')
for(let i=0;i<4;i++)await tap()
await wait(200);assert(await page.isEnabled('#sorry'));await page.click('#sorry')
await page.click('#menu');await page.screenshot({path:'Controls.png'})
for(let i=0;i<12;i++){await page.locator('#moods button').nth(i).click();await wait(60);await page.click('#menu')}
await page.fill('#line','Call me Raphael');await page.press('#line','Enter')
await page.reload();await wait(180);assert((await page.innerText('#msg')).includes('Raphael'))
await page.click('#menu');await page.click('#clear');await page.reload()
assert(!(await page.innerText('#msg')).includes('Raphael'))
assert.equal(errors.length,0);console.log('PASS touch, sulk, apology, moods, memory and erase')
}finally{await b.close()}
})()
