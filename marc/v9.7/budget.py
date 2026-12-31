import csv
from decimal import Decimal
url='https://www.kbt18650battery.com/products/kbt-12v-2600mah-rechargeable-li-ion-battery-dc5521-male-connector-replacement-battery-pack-with-charger-compatible-with-12v-device-rc-car-boat-robot-diy-led-light-strip-cctv-camera'
head,*rows=csv.reader(open('../stock-power/Order.csv'))
rows=[r for r in rows if r[0]!='Workshop' and not r[1].startswith(('Palm Power','XT30','Stock protected'))]
rows.extend([['Hold','KBT-12-26A with charger',1,'23.99',url,'KBT','Verify stock, pack ratings and cable fit'],['Quote','Rated mating DC5521 socket and strain relief',1,'','','Pending','Confirm polarity and entire current path'],['Quote','M3 x 8 low head for saddle',2,'','','Pending','Check kit and pilot fit']])
csv.writer(open('Order.csv','w'),lineterminator='\n').writerows([head]+rows)
for reuse in [False,True]:
 cost=sum(Decimal(r[3] or 0) for r in rows if not(reuse and r[1].startswith(('M3 × 14','M3 × 22','M3 × 40','18 AWG','Adafruit 1881'))))
 print(cost,cost*Decimal('1.08875'),400/Decimal('1.08875')-cost)
