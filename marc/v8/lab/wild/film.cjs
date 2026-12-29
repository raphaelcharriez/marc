const {chromium}=require('../../../../lab/node_modules/playwright-core'),fs=require('fs');
(async()=>{let b=await chromium.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',args:['--enable-unsafe-swiftshader']});try{let p=await b.newPage({viewport:{width:1100,height:940}});p.setDefaultTimeout(5000);p.on('pageerror',e=>console.log(e.message.slice(0,150)));await p.goto('file://'+process.cwd()+'/Marc-Wild.html');await p.waitForSelector('dd');await p.click('#play');await p.screenshot({path:'preview.png'});
for(let i=0;i<6;i++){await p.locator('nav button').nth(i).click();console.log(await p.locator('h2').innerText())
for(let j=0;j<75;j++){
let uri=await p.evaluate(([i,j])=>{
let slider=document.querySelector('input');slider.value=j*2;slider.dispatchEvent(new Event('input'))
let c=document.createElement('canvas');c.width=1280;c.height=720;let g=c.getContext('2d');g.fillStyle='#132225';g.fillRect(0,0,1280,720);g.drawImage(document.querySelector('canvas'),0,0)
g.fillStyle='#ffbf6d';g.font='bold 20px Arial';g.fillText('MARC   /   V8.1A    +    0'+(i+1),952,75)
g.font='bold 38px Arial';g.fillStyle='#fff6e8';g.fillText(document.querySelector('h2').textContent,952,146)
let a=document.querySelectorAll('dd');for(let z=0;z<5;z++){g.font='20px Arial';g.fillStyle='#b4d2c8';g.fillText(['Pivot travel','Displacement','Turn span','Pitch span','Neck span'][z],952,242+z*48);g.fillStyle='#fff6e8';g.fillText(a[z].textContent,1140,242+z*48)}
g.save();g.translate(1090,559);g.scale(.98,.98);g.strokeStyle='#ffbf6d';g.lineWidth=3;g.beginPath();document.querySelector('#trail').getAttribute('points').split(' ').forEach(pt=>g.lineTo(...pt.split(',').map(Number)));g.stroke();let dot=document.querySelector('#dot');g.beginPath();g.arc(+dot.getAttribute('cx'),+dot.getAttribute('cy'),7,0,Math.PI*2);g.fillStyle='#51dcca';g.fill();g.restore()
g.fillStyle='#ffbf6d';g.fillRect(0,712,1280*(j+1)/75,8);return c.toDataURL('image/jpeg',.94).split(',')[1]},[i,j]);fs.writeFileSync('frames/'+(1000+75*i+j)+'.jpg',Buffer.from(uri,'base64'))}}
await p.selectOption('#more',{index:197});await p.selectOption('#surface',{index:1});await p.selectOption('#cam',{index:2});console.log(await p.locator('aside').innerText())
}finally{await b.close()}})()
