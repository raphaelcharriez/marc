from pathlib import Path as P
p=P('studio.html');s=p.read_text()
s=s.replace('Export ratings ↓','Export library ↓').replace('<select id=emotion','<select id=origin aria-label="Movement source"><option>All moves</option><option>Generated</option><option>Originals</option></select><select id=emotion')
s=s.replace('<div id=stats>', '''<section id=learning style="padding:14px;margin-bottom:12px"><div class=row><h2>Learn from my ratings</h2><small class=mint id=summary></small></div>
<div class=tools><select id=scope aria-label="Parents"><option>My favorites</option><option>This move</option></select><select id=spread aria-label="Variation"><option value=".55">Subtle</option><option selected value="1">Balanced</option><option value="1.65">Adventurous</option></select><button class=primary id=train>Generate moves</button></div>
<div class=label id=tip></div><div role=status class=mint id=info></div></section><div id=stats>''')
s=s.replace('<div class=hero>', '<div class=mint id=lineage></div><div class=hero>')
s=s.replace('The export includes the motion descriptors for future learning. Rating does not retrain the movement model.', '''Each batch fits a similarity model to your current votes. Love = 1, Funny = 0.55, Pass = −1. Loved policies supply parents, or Funny if no Love exists. The generator varies wheel, neck and pitch controls and tests 72 candidates in MuJoCo. Up to three distinct matches passing both simulated surfaces join the library. Re-rate these to evolve another generation. Names, notes and emotions do not affect physics. Generated clips preview their first parent’s emotion. Export includes generated motions, controls and votes.''' )
s=s.replace('</details>','</details><details><summary>MuJoCo 4.2.0 · licenses</summary><pre>MJ_LICENSE</pre></details>')
s=s.replace('let db={},',"""const original=clips.length,genKey=key+'.offspring'
try{clips.push(...JSON.parse(localStorage.getItem(genKey)||'[]'))}catch{}
let db={},""")
s=s.replace("||names[i]||'Discovery #'", "||names[i]||(clips[i].parents?'Variation '+(i-original+1):'')||'Discovery #'").replace("||suggest[task]||'Neutral'","||suggest[task]||clips[task].preview||'Neutral'").replace(":suggest[task]?'Suggested'",":(suggest[task]||clips[task].preview)?'Suggested'")
s=s.replace('let a=entry(i),r=',"if($('#origin').selectedIndex==1&&!v.parents||$('#origin').selectedIndex==2&&v.parents)return;let a=entry(i),r=").replace("n+' / 198 rated'","n+' / '+clips.length+' rated';$('progress').max=clips.length").replace('n==198','n==clips.length')
s=s.replace('list(reveal);draw()', 'list(reveal);brief();draw()').replace("'#filter','#emotion'","'#filter','#emotion','#origin'").replace("$('#filter').selectedIndex=$('#emotion')","$('#origin').selectedIndex=$('#filter').selectedIndex=$('#emotion')")
s=s.replace('let json={schema:key,','let json={schema:key,generated:clips.slice(original),').replace("let changes={}","""let changes={},extras=j.generated||[]
 if(!Array.isArray(extras)||!extras.every(valid)||new Set(extras.map(c=>c.id)).size!==extras.length)throw Error()
 let added=extras.filter(c=>!clips.some(v=>v.id===c.id))
 for(const c of extras){let old=clips.find(v=>v.id===c.id);if(old&&JSON.stringify(old.p)!==JSON.stringify(c.p))throw Error()}""").replace("if(!clips.some(c=>c.id===r.id))","if(!clips.concat(added).some(c=>c.id===r.id))").replace('...entry(clips.findIndex(c=>c.id===r.id))','...db[r.id]').replace('length;if(!n){','length;if(!n&&!added.length){').replace("confirm('Merge '+n","confirm('Add '+added.length+' generated moves and merge '+n").replace('db={...db,...changes};save();','clips.push(...added);db={...db,...changes};save();keep();')
s=s.replace('let last=performance.now()', 'LEARN_JS\nlet last=performance.now()')
p.write_text(s)
