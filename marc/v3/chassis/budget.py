from pathlib import Path
import csv
from decimal import Decimal
root=Path(__file__).parent
with (root.parent/'parts.csv').open() as f:
 rows=list(csv.reader(f))[:9]
rows[3][4]=rows[5][4]='Listed price, unavailable at check'
rows[7][4]='V3 price reference, reconfirm SKU 22414'
rows[8][4]='Regular price reference, no protection hardware included'
rows.extend([
['Pivot','6804-2RS 20 x 32 x 7',2,'3.50','2-9 tier','https://jsbgreatbearings.com/product/6804-2rs-c3-emq-premium-rubber-seal-ball-bearing-abec-3-20x32x7-6804-2rs-6804rs/'],
['Wheels','624ZZ pack of ten, six used',1,'9.99','Marketplace listing','https://www.ebay.com/itm/162442914585']])
for group,n,amount in [('Power','Compatible balance charger and power supply',25),('Power','Rail conversion fuse cutoff low-voltage protection and bus adapter',35),('Head','RGB pixels and buffer',8),('Print','Rigid and flexible material consumed',18),('Wheels','Rear shoulder axles, front pins and spacers',12),('Wheels','Inserts and module fasteners',10),('Head','Dock and mounting hardware',8),('Electrical','Harness connectors and leads',10),('Chassis','Pivot deck rail and hatch fasteners',6),('Chassis','Straps and pads',2),('Reserve','Tax shipping and iteration',55)]:
 rows.append([group,n,1,str(amount),'Allowance',''])
total=Decimal('0')
with (root/'budget.csv').open('w') as f:
 w=csv.writer(f);w.writerow(rows[0]+['Line_USD'])
 for row in rows[1:]:
  cost=Decimal(row[3])*int(row[2]);w.writerow(row+[cost]);total+=cost
 w.writerow(['TOTAL','','','','','',total])
print(total)
