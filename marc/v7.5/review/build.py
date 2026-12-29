from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.utils import simpleSplit
from reportlab.lib.colors import HexColor
c=Canvas('review/Marc-V7.5-Review.pdf',pagesize=(612,792))
c.setTitle('Marc V7.5 | Pre-build engineering review')
ink='#172f36'; teal='#006c65'; amber='#984b13'
def txt(x,y,s,n=11,b=False,k=ink):
 c.setFillColor(HexColor(k));c.setFont('Helvetica-Bold' if b else 'Helvetica',n);c.drawString(x,792-y,s)
def box(x,y,w,h,k):
 c.setFillColor(HexColor(k));c.rect(x,792-y-h,w,h,stroke=0,fill=1)
def para(x,y,s,w=524,n=11):
 for l in simpleSplit(s,'Helvetica',n,w):
  txt(x,y,l,n);y+=n+4
 return y
def page(i,label,title,img,notes):
 box(44,32,24,5,'#ef9736');txt(79,38,'MARC   /   V7.5      +      '+label,10,True,teal)
 txt(44,84,title,26,True)
 c.drawImage(img+'.png',44,792-307,247,201,preserveAspectRatio=True)
 y=126
 for a,b in notes:
  txt(311,y,a,11,True,teal);y=para(311,y+18,b,253,10.5)+12
 assert y<345,y
 box(44,747,524,1,'#ccd9d8');txt(44,767,'PRE-BUILD REVIEW     /     CAD AND ESTIMATES ONLY',9,True,teal);txt(523,767,'0%d   /   04'%i,9,True)
def section(y,t,s):
 txt(44,y,t,14,True);end=para(44,y+20,s);print(t,end)
def ask(t,s):
 box(44,639,524,90,'#fff1dd');txt(58,660,t,11,True,amber);print(para(58,679,s,490,10.5));c.showPage()
page(1,'REVIEW REQUEST','Can Marc move the way we intend?','Ivory',[
('The intended experience','A small indoor companion that rolls away from a poke, inches back, turns its head and giggles through short body movements.'),
('What to preserve','Four conventional tires, one drive motor per side, smooth ivory side panels and a removable Galaxy S23 face. Two-wheel balancing is out of scope.')])
section(345,'Decision requested','Would you build one right-hand wheel module as drawn, change the mechanism first, or simplify it? Please flag any issue that would make the first powered trial unsafe or the results misleading.')
section(440,'Five actuators and a passive suspension','Two front gearmotors provide differential steering. Two independent rocker servos rotate the side bars. A micro servo turns the phone head. Four compression springs support the deck. The phone handles touch, face and audio. An ESP32-S3 Feather handles local motion control. Learned gestures are future work.')
section(553,'What exists today','The assembled CAD and print inventory agree by volume for 71 installed printed pieces. This checks part accounting only. No printed fit, measured mass, motor current, spring response or powered motion has been validated.')
ask('HOW TO RESPOND','Please return your top three concerns. For each, give the failure mode, the cheapest test that could disprove it and a pass criterion. Mark it as blocking the print, blocking power, or suitable for a later revision.')
page(2,'MECHANICAL','Will the wheels scrub or bind?','Hub',[
('Right module  /  CAD detail','Pololu #5142 gearmotor, #1079 hub, printed front core and TPU tread. The rear wheel rolls freely on 624ZZ bearings.'),
('Rocker load path','A 6804-2RS bearing supports the pivot. A standard 12 V ST3215 drives the horn. Verify that the pivot carries radial loads without side-loading the servo output.')])
section(344,'Steering on four fixed wheel axes','The wheelbase is 111 mm, track 168 mm and wheel diameter 68 mm. A free rear wheel can roll longitudinally, but turning still requires lateral slip. A high-grip tread may stall the drive or twist a side bar before Marc can pivot. No friction coefficient or minimum turning radius has been measured.')
section(452,'A test that separates the causes','Start with the suspension locked. Check axial play, hub slip and wheel runout on one module. Sweep the unpowered linkage with the horn disconnected and check cable slack. After power review, compare unloaded and loaded drive current at the same command. Repeat on both sides before testing turns.')
section(560,'Two-module test','Ballast the chassis to the target axle loads. Compare a gentle arc with a slow pivot on wood and a rubber mat. Log yaw, wheel speed, peak current and visible tread slip. Stop on binding or loss of control.')
ask('MECHANICAL REVIEW','Would you narrow or crown the rear tread before changing the drive ratio? What pivot tolerances and servo torque margin would you require for asymmetric gestures with the phone installed?')
page(3,'STATICS','How much spring travel is usable?','Lock',[
('Neutral pose  /  full mobile estimate','1.658 kg total, including a 168 g phone and 59 g battery. About 1.021 kg rides on the springs. The remaining 0.638 kg moves with the lower hardware. Values rounded.'),
('Center of gravity','34.74 mm behind the front axle, 0.77 mm right of center and 60.70 mm above the floor. Head centered. Reweigh after changing the harness or power layout.')])
section(337,'Axle reactions and guide loading are different','Rear share = 34.74 / 111 = 31.3%. The front carries 68.7% (1.139 kg equivalent). The sprung CG is 21.18 mm ahead of the spring midpoint. Equal spring travel leaves about 0.212 N m of pitch moment for the guides to react. Friction or deck pitch could invalidate the equal-load model.')
section(440,'First-order vertical model  /  Lee LCM055D08S','Four springs at 0.516 N/mm each. Free length 21 mm, neutral seat gap 17.6 mm, stops at ±2.2 mm. Each carries 1.021 × 9.81 / 4 = 2.50 N. Predicted sag = 2.50 / 0.516 - 3.40 - shim thickness, in mm. Ideal undamped bounce frequency is 7.16 Hz. Damping and coil clearance remain unverified.')
for i,row in enumerate([['Four equal shims','Sag','Bump left','Droop left'],['None','1.45 mm','0.75 mm','3.65 mm'],['1.20 mm each','0.25 mm','1.95 mm','2.45 mm']]):
 box(44,536+28*i,524,27,['#daeae8','#f2f6f6','#e9f5ef'][i])
 for x,s in zip([55,230,336,450],row):txt(x,554+28*i,s,10.5,i!=1)
ask('SUSPENSION REVIEW','Would you change the guide layout before trying the 1.2 mm shims? Measure each corner while adding and removing ballast. Check breakaway, return error and coil clearance at the stops before dynamic tests.')
page(4,'POWER AND VALIDATION','What blocks a powered trial?','Power',[
('Proposed power tree','3S 650 mAh XT30 pack, 11.1 V nominal. Hobbywing 30603003 at 8.4 V feeds both rockers via Bus Servo Adapter A.'),
('Second branch','30607000 at 5 V feeds the DRV8833 drive stage, SG92R neck and buffered ear LEDs. Feather uses USB on the bench. Phone uses its own battery. Mobile logic supply needs confirmation.')])
section(338,'Controller conflict and bench limits','The legacy 9 V minimum rejects the proposed 8.4 V rail. Keep the interlock intact and leave the rockers disarmed until a revised controller is validated. Confirm safe startup, command timeout and manual restart. The Korad KA3005P bench path is limited to 3 A for separate branch tests.')
section(444,'Combined load and protection','Assuming 5.4 A at 8.4 V and 5 A at 5 V, input is about 7.45 A at 10.5 V and 90% efficiency. This is a screening case, not measured demand. Capture braking overshoot, inrush and rail sag. The regulator has only 0.65 mm nominal hood clearance. Check leads and enclosed temperatures.')
section(550,'Battery operation remains on hold','Resolve independent isolation, fuse coordination, per-cell shutdown, sense-wire faults and reverse energy handling. The proposed alarm cannot disconnect the pack. The $432.40 mobile estimate already exceeds the $400 target before protection, tax and freight. Phone and tools are excluded.')
ask('ELECTRICAL REVIEW','Which rail would you change first? Please propose a protection topology and the minimum evidence needed before connecting the pack. Would you retain the 8.4 V branch given its volume and unknown rocker torque?')
c.save()
