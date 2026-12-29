"""mm and grams. Axis order: right, back, up. Origin at lift pivot."""
items=[]
def put(n,p,d,m,c,j='base'):items.append((n,p,d,m,c,j))
put('3S pack max',(0,-9,0),(32,65,25),82,'battery')
put('Feather S3',(0,19,17.6),(52.3,22.7,7.2),6.3,'board')
put('BNO085',(-16,-12,16.5),(25.6,22.7,4.6),2.5,'board')
put('DRV8833',(17,-12,17),(22,17,6),2,'board')
put('SG92R inverted',(5,0,-28),(23,11,29),9,'yaw','head')
put('QT Py C3',(0,15,3),(22,17.8,5.7),2.1,'board','head')
for k in [-1,1]:
 side='L' if k<0 else 'R'
 put('ST3215 '+side,(k*41,10,0),(42,40,20),55,'lift')
 put('5142 '+side,(k*55,-46,0),(32,12,10),11,'drive',side)
 put('Encoder clearance '+side,(k*35,-46,0),(8,16,16),1,'board',side)
 put('Shaft '+side,(k*76,-46,0),(10,3,3),0,'shaft',side)
 put('Ear PCB '+side,(k*54,0,35),(23,13,2),3,'board','head')
# Additional estimated masses, avoiding double counting. Head local origin Y -14, Z 82.
extra=[('housing, power and fasteners',(0,0,0),229,'base'),('S23',(0,-30.6,0),168,'head'),('head shell and neck',(0,0,0),164,'head')]
for k,side in [(-1,'L'),(1,'R')]:
 extra.extend([('carrier',(103*k,9.5,0),70,side),('front',(84*k,-46,0),45,side),('rear',(84*k,65,0),45,side)])
