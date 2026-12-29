const fs=require('fs'),assert=require('assert'),vm=require('vm')
let ids={},document={getElementById:id=>ids[id]??=( {insertAdjacentHTML(_,s){let [,id,n]=s.match(/range" id="(.)".*value="([.0-9]+)"/);document.getElementById(id).value=n},setAttribute(){}} )}
document.getElementById('pitch').value=5
let context={document}
vm.runInNewContext(fs.readFileSync('Marc-V8.html','utf8').split('<script>')[1].split('</script>')[0],context)
console.log(ids.result.innerHTML,ids.dz.textContent)
assert(ids.dz.textContent.includes('-5.7'))
for(let [s,u,i] of [[1,25,'0.143'],[1,50,'0.198'],[2,25,'0.170'],[2,50,'0.248']]){
 context.preset(s);context.setMu(u);console.log(ids.result.innerHTML.slice(0,50))
 assert(ids.result.innerHTML.includes(i))
}
