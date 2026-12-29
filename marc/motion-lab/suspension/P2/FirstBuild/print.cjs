const {chromium}=require('../../../../../lab/node_modules/playwright-core');
(async()=>{
let b=await chromium.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'});
try{let p=await b.newPage();await p.goto('file://'+process.cwd()+'/Marc-Build.html');
for(let id of ['','spring','t2']){if(id)await p.locator('#'+id).check();console.log(await p.innerText('#out'))}
await p.evaluate(()=>resetAll());await p.emulateMedia({media:'print'});
console.log(await p.evaluate(()=>[...document.querySelectorAll('section')].map(x=>x.offsetHeight)));
await p.pdf({path:'Marc-Build.pdf',printBackground:true,preferCSSPageSize:true})}finally{await b.close()}})()
