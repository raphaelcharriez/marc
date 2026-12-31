from pathlib import Path
import csv,html
rows=list(csv.reader(open('../v9.3/Shopping.csv')))[1:]
base='https://palmbeachbots.com/products/'
items=[]
for phase,name,q,cost,url,note in rows:
 if not cost and phase=='Hold':continue
 if phase=='Stock':continue
 evidence='Pololu list' if 'pololu.com' in url else 'Saved Amazon estimate' if url else 'Unpriced'
 items.append([phase,name,q,cost,url,evidence,note])
for item,num,cost in [('5 V regulator D24V50F5',2851,'32.95'),('WS2811 diffused 5 mm LEDs x10',2535,'7.84')]:
 items.append(['Power fit',item,'1',cost,f'https://www.pololu.com/product/{num}/specs','Pololu list','Bench test before integration'])
for phase,name,cost,slug in [('Battery','Palm Power Gen2 3S 300 mAh','12.99','palm-power-3s-300mah-xt30-gen2-65c-lipo-battery'),('Battery','XT30 male pigtail','1.39','xt30-connector-male-with-pigtail'),('Workshop','SkyRC B6 Neo','39.99','b6-neo-compact-smart-charger-for-1-6s-lipo-b6neo'),('Workshop','XT30 charging adapter','1.99','xt30-charging-adapter-for-b6-neo')]:
 items.append([phase,name,'1',cost,base+slug,'Third-store comparison','Pending supplier decision and compatibility checks'])
for x in ['Per-cell discharge protection with automatic cutoff','DC fuse and holder, rated disconnect','Harness, connectors, strain relief, insulation','Pack retention and regulator mount','LED buffer, bypass capacitors, pull-up, bus parts','Horn retainers and wraps if missing','Charger input supply and cable if missing','Filament if missing','Shipping']:
 items.append(['Open',x,'1 set','','','Unpriced','Enter actual cost, zero only if covered'])
with open('Shopping.csv','w') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['Stage','Item','Qty','Line USD','URL','Evidence','Condition']);w.writerows(items)
doc=['''<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Marc V9.4 • power budget</title><style>body{max-width:900px;margin:auto;font:16px/1.5 system-ui;color:#163b3c;background:#faf8ef;padding:16px}header{position:sticky;top:0;background:#143639;color:white;padding:16px;border-radius:14px}strong{color:#ffd588}input{max-width:85px;padding:7px}td{padding:9px;border-bottom:1px solid #ccc}a{color:#086967}small{display:block}table{width:100%}</style>
<h1>Marc / 9.4　$400 check</h1><p>Planning only. Line prices include the displayed quantity. Battery and charging lines compare a third supplier pending approval. Enter delivered costs for unknowns. Tax is an adjustable flat estimate on all included rows. Phone and tools excluded by default. Changes last until reload.</p>
<header><label>Tax % <input id=tax type=number step=.001 value=8.875 min=0></label> <label><input id=tools type=checkbox> Include charger + adapter</label><br><strong id=result></strong></header><table>''']
for phase,name,q,cost,url,evidence,note in items:
 title=html.escape(name)
 if url:title=f'<a href="{url}">{title}</a>'
 doc.append(f'<tr><td>{title} × {q}<small>{phase} · {evidence} · {html.escape(note)}</small></td><td><input class=price type=number min=0 step=.01 placeholder="TBD" data-group="{phase}" value="{cost}"></td></tr>')
doc.append('''</table><script>function update(){let total=0,missing=0;for(const el of document.querySelectorAll('.price')){if(el.dataset.group==='Workshop'&&!tools.checked)continue;if(!el.value)missing++;total+=Number(el.value)}let cost=total*(1+Number(tax.value)/100);result.textContent='$'+cost.toFixed(2)+' estimated · $'+Math.abs(400-cost).toFixed(2)+(cost>400?' over':' remaining')+' · '+missing+' unpriced'}document.oninput=update;update()</script>''')
Path('Budget.html').write_text('\n'.join(doc))
for extra in [False,True]:
 x=sum(float(r[3] or 0) for r in items if extra or r[0]!='Workshop')
 print(x,x*1.08875,400/1.08875-x)
