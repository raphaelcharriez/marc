# Clearance models in mm. Component origin is the geometric center in XY.
del fixed['Pack envelope']
fixed['Power_Pack']=B(1,0,58,31,-17.8,-1.8)
fixed['Power_Alarm']=B(0,0,40,29,0,11)
fixed['Power_Fuse']=B(-33,31,14,22,-15,-4)
fixed['Power_XT30']=B(-36,-18,10,29,-5.8,4.2)
fixed['Power_Adapter']=B(79,-27,18,42,-14,19)
fixed['Power_UBEC']=B(76,22,10,50,4,21)
fixed['Power_Latch']=B(76,12,8,25.4,-18,2.32)
fixed['Power_Button']=B(88,38,12,10,-10,0)
# Rear service cover and divider, no interruption to primary chassis
case=rr(46,108,6,68,97).rotate((0,90,0)).translate((0,0,3))
case-=B(81,0,29,104,-18,24)
case-=B(94,38,8,12,-11,1)
for k in range(-4,5):
 case-=B(96,k*7,7,3,6,19)
fixed['Power_Hood']=case
# Lower the floor by 3mm in the tray center. Keep rail lands in place.
tray=fixed['17_cassette']
tray+=B(0,0,69,39,-26,-20.6)
tray-=B(0,0,66,34,-18.3,-14)
for x in [-20,20]:
 tray-=B(x,0,9,38,-26.2,-25.2)
 for y in [-17.9,17.9]:tray-=B(x,y,9,3,-27,-17)
fixed['17_cassette']=tray
# Separable shelf on four lands. Keep the cell clear of the alarm PCB.
for x in [-12,12]:
 for y in [-18,18]:
  tray+=B(x,y,6,2.4,-7,-1.5)
fixed['17_cassette']=tray
fixed['Power_Shelf']=B(0,0,45,38.5,-1.5,-.3)
for x in (-14,14):
 for y in (-16,16):fixed['Power_Shelf']-=B(x,y,6,2,-2,1)
# reserve cable bend space at the back of the adapter
fixed['Power_Leads']=B(91,-27,5,43,-14,19)
for n,g in fixed.items():
 if n.startswith(('Power','17_')):print('geometry',n,len(g.decompose()),g.status(),flush=True)
