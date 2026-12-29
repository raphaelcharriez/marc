const {chromium}=require('../lab/node_modules/playwright-core'),assert=require('node:assert/strict'),path=require('node:path'),{pathToFileURL}=require('node:url'),fs=require('node:fs');
(async()=>{
const b=await chromium.launch({channel:'chrome'});
try{
 const p=await b.newPage(),dir=path.resolve('office/S22')
 await p.goto(pathToFileURL(path.join(dir,'Start.html')).href)
 assert(await p.evaluate(()=>[...document.images].every(i=>i.naturalWidth>0)))
 assert.equal(await p.locator('output').count(),45)
 fs.writeFileSync(path.join(dir,'Blank.csv'),await p.evaluate(()=>records().replaceAll('\r','')))
 await p.pdf({path:path.join(dir,'Bench.pdf'),preferCSSPageSize:true,printBackground:true})
 await p.locator('input[type=number]').first().fill('145.87')
 await p.locator('select').first().selectOption('Review')
 await p.reload()
 assert.equal(await p.locator('output').first().textContent(),'-0.13')
 const [dl]=await Promise.all([p.waitForEvent('download'),p.click('#download')])
 assert(fs.readFileSync(await dl.path(),'utf8').includes('"145.87","-0.13","Review"'))
 console.log('45 measurements, reload, signed delta and download passed')
}finally{await b.close()}
})()
