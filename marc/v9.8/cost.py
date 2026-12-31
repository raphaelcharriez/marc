import csv
from decimal import Decimal as D
head,*rows=csv.reader(open('../v9.7/Order.csv'))
rows=[r for r in rows if not r[1].startswith(('Littelfuse 0FHM','Rated mating'))]
rows.extend([
['Hold','Tensility 50-00616 molding jack',1,'2.44','https://www.digikey.com/en/products/detail/tensility-international-corp/50-00616/10261132','DigiKey','Verify KBT mating depth, insulation and strain relief'],
['Hold','Keystone 3568 MINI through-hole',1,'2.00','https://www.digikey.com/en/products/detail/keystone-electronics/3568/2137306','Allowance only','Confirm actual price'],
['Hold','Carrier board and mounting provision',1,'5.00','','Allowance only','Unquoted. Verify footprint, copper, terminals and insulation']])
csv.writer(open('Order.csv','w'),lineterminator='\n').writerows([head]+rows)
for reuse in [False,True]:
 cost=sum(D(r[3] or 0) for r in rows if not(reuse and r[1].startswith(('M3 × 14','M3 × 22','M3 × 40','18 AWG','Adafruit 1881'))))
 print(cost,cost*D('1.08875'),400/D('1.08875')-cost)
