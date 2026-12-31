import csv
from pathlib import Path
from decimal import Decimal as D
rows=list(csv.reader(open('../v9.4/Shopping.csv')))[1:]
for r in rows:
 stage,item,q,price,url,ev,note=r
 if stage in ('Battery','Workshop'):r[5]='Palm Beach Bots'
 if stage=='Workshop':r[6]='Workshop only. Verify input supply and charging compatibility.'
 if stage=='Battery':r[6]='Hold pending protection, physical fit and charge limits.'
 if 'Charger input' in item:r[0]='Workshop'
 if 'DC fuse' in item:r[1]='DC fuse, source holder, switch access and insulation'
 if 'Pack retention' in item:r[1]='Battery liner and regulator mounting hardware'
 if 'Horn retainers' in item:r[6]='Check actual included hardware before assigning zero.'
 if '2595' in item:r[6]='Signal only. Verify levels and timing.'
rows.append(['Power fit','FingerTech Mini Power Switch',1,'8.89','https://palmbeachbots.com/products/fingertech-mini-power-switch','Palm Beach Bots','Hold for terminal insulation, accessible installation, rating and load review'])
def stage(r):
 if r[0]=='Workshop':return 'Workshop'
 if not r[3]:return 'Quote'
 if r[0]=='Fit':return 'Fit first'
 if r[0]=='Assembly':return 'After fit'
 if r[0]=='Electronics':return 'Verify layout'
 return 'Hold'
with open('Order.csv','w') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['Decision','Item','Qty','Line USD','Link','Source','Check'])
 for r in rows:w.writerow([stage(r),*r[1:]])
total=sum(D(r[3] or 0) for r in rows if stage(r)!='Workshop')
print(total,total*D('1.08875'),D('400')/D('1.08875')-total)
s=Path('../v9.4/budget.py').read_text()
s=s[s.index('doc=['):].replace('V9.4','V9.5').replace('9.4　','9.5　').replace('Battery and charging lines compare a third supplier pending approval.','Palm Beach Bots included. Workshop charging gear excluded by default. Hold means do not order yet.').replace('Include charger + adapter','Include workshop').replace('if(!el.value)missing++','if(!el.value)missing++')
items=[[stage(r),*r[1:]] for r in rows]
import html
exec(s[:s.index('for extra in')])
