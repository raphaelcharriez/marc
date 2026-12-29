import csv,json
u=json.load(open('../motion-lab/suspension/P2/FirstBuild/urls.json'))
data="""Drive|Pololu 5142|2|29.95|p5142
Drive|4763 leads|2|3|p4763
Drive|1079 hub pair|1|9.95|p1079
Drive|1954 screw pack|1|3.71|p1954
Drive|ST3215 22414 12 V|2|21.99|servo
Drive|6804 2RS|2|3.50|https://jsbgreatbearings.com/product/6804-2rs-c3-emq-premium-rubber-seal-ball-bearing-abec-3-20x32x7-6804-2rs-6804rs/
Drive|624ZZ ten pack|1|9.99|https://www.ebay.com/itm/162442914585
Drive|6805 2RS|1|5.90|https://jsbgreatbearings.com/product/6805-2rs-c3-emq-premium-rubber-seal-ball-bearing-abec-3-25x37x7-6805-2rs-6805rs/
Drive|K&S 4 mm|1|9.99|9822
Drive|K&S 5 mm|1|10.99|9823
Control|Feather S3|1|17.50|a5477
Control|DRV8833|1|10.95|p2130
Control|Bus Servo Adapter A|1|4.99|bus
Control|SG92R|1|5.95|a169
Control|RGB pixels and buffer|1|8|estimate
Power|Tattu 650 3S XT30|1|17.99|https://www.getfpv.com/tattu-650mah-3s1p-75c-11-1v-lipo-battery-pack-with-xt30-plug.html
Power|Hobbywing 30607000 5A AIR|1|13.99|https://www.hobbywingdirect.com/collections/ubec/products/ubec-5a-air
Power|Pololu HP switch|1|8.95|p2813
Power|Per-cell alarm|1|5.99|https://pyrodrone.com/products/1-8s-lipo-battery-voltage-tester-low-voltage-buzzer-alarm
Power|Fusing terminals insulated XT30 harness and power button|1|17|estimate
Build|Fasteners shim straps inserts|1|16|estimate
Build|Material consumed|1|18|estimate
Charging|ToolkitRC M4 Pocket|1|29.99|https://www.toolkitrc.com/product/m4-pocket/
Upgrade|IMU 4503|1|9.95|a4503
Upgrade|Lee LCM055D08S four plus spare|5|8.04|spring"""
rows=[]
for row in data.splitlines():
 g,n,q,c,k=row.split('|');q=int(q);c=float(c)
 url=u.get(k,'https://www.pololu.com/product/'+k[1:] if k.startswith('p') else 'https://www.adafruit.com/product/'+k[1:] if k.startswith('a') else k)
 rows.append([g,n,q,c,round(q*c,2),url])
with open('BOM.csv','w') as f:
 w=csv.writer(f);w.writerow(['Phase','Part','Qty','Unit USD','USD','Source or estimate']);w.writerows(rows)
for i in [-3,-2,-1,None]:
 t=sum(r[4] for r in rows[:i]);print(round(t,2),round(t*1.08875,2),round(400/1.08875-t,2))
