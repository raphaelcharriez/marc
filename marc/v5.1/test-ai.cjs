const {chromium}=require('../../lab/node_modules/playwright-core'),assert=require('assert')
;(async()=>{
let b=await chromium.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',args:['--enable-unsafe-swiftshader']})
try{
let page=await b.newPage({viewport:{width:915,height:412},hasTouch:true,isMobile:true}),errors=[]
page.on('pageerror',e=>{if(errors.length<2)console.log(e.message);errors.push(e)})
page.setDefaultTimeout(3500)
await page.goto('http://127.0.0.1:17851/')
async function ask(q){
 await page.click('#menu');await page.fill('#line',q);await page.press('#line','Enter')
 await page.waitForSelector('#busy',{state:'hidden',timeout:35000})
 console.log(await page.innerText('#msg'))
}
await ask('Be more playful');await ask('Remember that my bicycle is called Waffle')
await page.reload();await page.waitForTimeout(200)
assert.equal(await page.inputValue('#play'),'0.75');await ask('What did I name my bicycle?')
assert.match(await page.innerText('#msg'),/waffle/i)
await ask('What could I do with my bicycle this weekend? Use its name.');await ask('I just fixed its wheels and I am so proud!')
await page.screenshot({path:'AI.png'})
await page.click('#menu');await page.screenshot({path:'Controls.png'})
await page.click('summary');assert.match(await page.innerText('#transcript'),/weekend/i)
await page.click('#clear')
assert.equal(await page.evaluate(()=>localStorage.getItem('marc.notes')),'[]')
assert.equal(errors.length,0)
}finally{await b.close()}
})()
