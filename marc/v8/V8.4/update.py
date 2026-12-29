from pathlib import Path
import csv
p=Path('plates.py')
s=p.read_text().replace("('S3 envelope',flat,B(0,0,23.5,18,0,6.5)))","('S3 envelope',flat,B(0,0,23.5,18,0,6.5)),('Rocker dummy',flat,g['R ST3215']+g['R servo_tail']+g['R horn']))")
p.write_text(s)
s=Path('../V8.3/Prime/make.py').read_text().replace('V8.3','V8.4').replace('v83two','v84two')
s=s.replace("line(A,'B0CJFS7VPL','uxcell 624ZZ • 25',7.99,'4 × 13 × 5 mm. Six plain shielded bearings. No flange.')","""line(A,'B0CJFSCRQD','uxcell 623ZZ • 15',6.99,'Six 3 × 10 × 4 mm. Test M3 shank and inner race contact. Only for revised wheels.')
line(A,'B0H66XZZ73','25 × 35 shim kit • 80',14.99,'Use ONE 0.50 mm ring only. Confirm actual thickness and flatness.')
line(A,'B0CS6VS1DJ','Waveshare ESP32-S3-Zero',11.51,'Headerless. Check board height and USB clearance. Different firmware target from Feather.')""")
s=s[:s.index('for q,name,note')] + """line(H,'B0GT8JHLLR','STS3215 alternate • HOLD',28.98,'Reserve only. No verified fit to ST3215 housing, 14 mm bolt circle, spline or connector. Use plate 00 rocker dummy instead.')
""" + s[s.index('for st in [P,A,C,F,H]'):]
s=s.replace('Unpriced hold','Hold • priced for comparison').replace("label='Search' if st==H else ","label=").replace('value=0> Tax','value=16> Tax').replace('Shipping and fees','Freight + consumables').replace('The six holds are Amazon searches only. The priced subtotal excludes them.','Includes $10 shipping and $6 office consumables as allowances. The servo is a price scenario only. Set its amount to zero to calculate the dummy build.').replace('The conditional group','The conditional group').replace("+' lines unpriced'","+' fields blank • servo fit pending'")
Path('order.py').write_text(s)
r=list(csv.reader(open('../V8.3/Hardware.csv')))
with open('Hardware.csv','w') as f:
 w=csv.writer(f)
 for a in r:
  if a[0] in ['Front sleeve','Rear sleeve']:continue
  if a[0]=='Axles':a=['Axles','623ZZ 3x10x4 mm',6,'No sleeves. Check M3 passes freely.']
  if a[0]=='Spacers':a=['Spacers','Plate 19 PETG',10,'2 x 1 mm, 6 x 2 mm and 2 x 11 mm']
  if a[0]=='Yaw':a[3]='One stationary 25 x 35 x 0.50 shim below spindle flange'
  if a[1].startswith('ESP32'):a=['Board','ESP32-S3-Zero',1,'Headerless. Alternate Feather layout retained']
  if a[1].startswith('IMU'):a=['Board','Pololu 2798 candidate',1,'Verify firmware and pads']
  if a[0]=='Rocker':a=['Rocker','Plate 00 dummy',1,'Real servo held for measurement']
  w.writerow(a)
