from decimal import Decimal as D
import csv
old='../../v3/integration/'
r=list(csv.reader(open(old+'budget.csv')))
rows=[x for x in r[1:-3] if not x[1].startswith(('Adafruit 5405','Dock contacts'))]
def item(name,c,url=''):
 rows.append(['Fixture',name,1,c,'Reference' if url else 'Allowance',url,c])
item('Pololu 1079 pair',9.95,'https://www.pololu.com/product/1079')
item('6805-2RS',5.90,'https://jsbgreatbearings.com/product/6805-2rs-c3-emq-premium-rubber-seal-ball-bearing-abec-3-25x37x7-6805-2rs-6805rs/')
item('Flexible four-way keyed harness',4)
item('Hub screws nuts and shims',5)
item('Extra 5V supply provision for separated drive',13.99)
item('Extra trial prints and longer bars',4)
b=sum(D(str(x[-1])) for x in rows if x[0]=='Fixture')
m=sum(D(str(x[-1])) for x in rows if x[0]=='Mobile')
with open('budget.csv','w') as f:
 w=csv.writer(f);w.writerow(r[0]);w.writerows(rows)
 for n,x in [('Fixture',b),('Mobile addition',m),('Total',m+b)]:
  print(n,x);w.writerow([n,'','','','','',x])
with open('harness.csv','w') as f:
 w=csv.writer(f)
 for x in csv.reader(open(old+'harness.csv')):
  n,i=x[:2]
  if n=='J14':continue
  if n=='J06':
   if i=='1':
    for j,(a,b) in enumerate([('Protected 5V head branch','head star 5V'),('GND','head star return'),('S3 GPIO14','U4 2A yaw'),('S3 GPIO4','U4 1A pixels')],1):w.writerow([n,j,a,b])
   continue
  if n in ['J03','J07'] and i=='1':x[2]='Separate regulated 5V drive'
  if n=='J15' and i=='3':x[2]='J06.3'
  if n=='J16' and i=='3':x[2]='J06.4'
  w.writerow(x)
