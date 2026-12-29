import csv, pathlib, zipfile
from decimal import Decimal as D
from xml.etree import ElementTree as ET
here=pathlib.Path(__file__).resolve().parent
def write(name,rows):
    with (here/name).open('w',newline='') as f: csv.writer(f).writerows(rows)
rows=[]
def add(stage,item,n,c,source='Allowance',link=''):
    rows.append([stage,item,n,c,source,link,format(D(str(c))*int(n),'.2f')])
for i,r in enumerate(list(csv.reader((here/'../chassis/budget.csv').open()))[1:-1]):
    if i in (11,16): continue
    add('Later' if i in (6,7,10) else 'Bench',*r[1:6])
for stage,p,name,n,c in [('Bench',4763,'30 cm SH motor leads',2,3),('Bench',2851,'5 V logic and head',1,32.95),('Bench',2859,'6 V drive',1,27.95),('Later',4094,'9 V lift candidate',1,44.95)]:
    add(stage,f'Pololu {p} {name}',n,c,'Catalog reference',f'https://www.pololu.com/product/{p}')
add('Later','Waveshare 25514 UART adapter',1,8,'Allowance','https://docs.waveshare.com/Bus_Servo_Adapter_A')
for stage,item,c in [('Bench','DC disconnect, input and branch fusing',16),('Bench','Capacitors, resistors and buffer carrier',5),('Bench','Head screws, washer and straps',8),('Later','Dock contacts and insulation',8),('Later','Cell protection, manual reset and transient control',30)]:
    add(stage,item,1,c)
total=lambda stage:sum(D(r[-1]) for r in rows if r[0]==stage)
b,l=map(total,['Bench','Later'])
print(b,l,b+l)
assert b<=400
write('purchase.csv',[['Phase','Part','Qty','Unit USD','Basis','Source','Line USD']]+sorted(rows,key=lambda x:x[0])+[[k,'','','','','',v] for k,v in [('Bench subtotal',b),('Later subtotal',l),('Full',b+l)]])
nets=[]
def jack(j,*pins):
    for i,p in enumerate(pins,1): nets.append([j,i,*p.split('|')])
jack('J01','Input +|F1 then protection then S1 then distribution +','Input -|return star')
for i,(v,d) in enumerate([(5,'J05 J06'),(6,'J07'),(9,'J11 J12 J13')],2):
    jack(f'J0{i}',f'{v}V|{d} positive via branch protection','GND|star return')
jack('J05','5V|Feather USB power VBUS','GND|Feather USB return')
jack('J06','5V|dock x -12 y +24 to head star','GND|dock x -12 y -24 to head star')
jack('J07','6V|DRV VIN','GND|DRV GND','S3 5|AIN1','S3 6|AIN2','S3 9|BIN1','S3 10|BIN2','S3 8|FLT with 10k to 3V3')
for j,m,a in [('J08','A',18),('J09','B',16)]:
    jack(j,'Green GND|encoder return',f'White B|S3 {a-1}',f'Yellow A|S3 {a}','Blue Vcc|Feather 3V3',f'Black M2|DRV {m}OUT2',f'Red M1|DRV {m}OUT1')
jack('J10','Feather 3V3|IMU VIN P0 P1','GND|IMU GND','S3 36|SCL','S3 35|DI','S3 37|SDA','S3 11|CS','S3 12|INT','S3 14|RST')
jack('J11','9V|adapter power +','GND|adapter power - and UART reference','S3 39 TX|adapter UART RX via level interface','S3 38 RX|adapter UART TX via level interface')
for j,id in [('J12',1),('J13',2)]:jack(j,'9V|servo V+','GND|servo GND',f'Adapter TTL signal|servo DATA ID {id}')
jack('J14','Head 5V|C3 USB power VBUS','Head GND|C3 USB return')
jack('J15','Head 5V|SG92R +','Head GND|SG92R return','C3 3 A1|U4 2A to 2Y to servo pulse')
jack('J16','Head 5V|all four pixel VDD','Head GND|all four pixel GND','C3 4 A0|U4 1A to 1Y via 330 ohm to L0 DIN')
import re
pins=re.findall(r'\b(S3|C3) (\d+)',str(nets))
assert len(set(pins))==len(pins)==19
write('harness.csv',[['ID','Circuit','From','To']]+nets)
ET.parse(here/'power.svg')
with zipfile.ZipFile(here/'Marc-V3.5.zip','w',zipfile.ZIP_DEFLATED) as z:
    for f in ['README.md','purchase.csv','power.svg','harness.csv','build.py','../chassis/budget.csv']:
        z.write(here/f,'electrical/'+f if '..' not in f else 'chassis/budget.csv')
