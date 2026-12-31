const {chromium}=require('../../../lab/node_modules/playwright-core'),assert=require('node:assert/strict'),path=require('node:path'),{pathToFileURL}=require('node:url');
(async()=>{
const b=await chromium.launch({channel:'chrome'});
try{
const p=await b.newPage()
await p.emulateMedia({media:'print'})
await p.goto(pathToFileURL(path.join(__dirname,'Guide.html')).href)
assert(await p.evaluate(()=>[...document.images].every(i=>i.naturalWidth>0)))
const gaps=await p.evaluate(()=>[...document.querySelectorAll('footer')].map(f=>f.getBoundingClientRect().top-f.previousElementSibling.getBoundingClientRect().bottom))
console.log(gaps)
assert(gaps.length===5&&Math.min(...gaps)>6)
await p.pdf({path:path.join(__dirname,'Guide.pdf'),preferCSSPageSize:true,printBackground:true,displayHeaderFooter:false})
}finally{await b.close()}
})()
