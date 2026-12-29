from pathlib import Path as P
p=P('build.py')
s=p.read_text()
s=s[:s.index('def tube()')]+s[s.index('stop=')-len('tie=tube()\n'):]
s=s.replace('tie=tube()',"""flat=(0,0,0);down=(180,0,0)
deck=B(37,0,88,132,21,26)
# top datum z 10, top down printing. Leave nut access under each end.
tie=B(-29.3,0,24,136,4.65,10)+B(-29.3,0,6,136,-4.75,5)
tie+=B(-29.3,0,24,111.6,-7,6)
""")
s=s.replace('cap=B(-29.3,62.2,24,11.6,5,10)','')
s=s.replace('cap-=C(x,62.2,1.7,4,12)','tie-=C(x,sign*62.2,1.7,4,12)')
s=s[:s.index(' # M2 through')]+s[s.index(' rail+=seat'):]
s=s.replace(" add('cap',cap,False,flat)","")
s=s.replace("place('crossmember',tie)","place('crossmember',tie,False,down)")
s=s.replace("for n,g in [('seat_test',coupon)","""endcheck=(tie^B(-29.3,61,30,22,-10,12)).rotate(down)
pilot=B(0,0,32,12,0,14)-C(-8,0,.85,3,16)-C(8,0,1.28,1,16)
for n,g in [('key_test',endcheck),('pilot_test',pilot),('seat_test',coupon)""")
p.write_text(s)
p=P('plates.py')
s=p.read_text().replace("'R_cap',","'pilot_test',").replace("'L_cap',","").replace("'04-Deck':['deck']","'04-Deck':['deck'],'05-Printed-key':['key_test','crossmember']")
p.write_text(s)
p=P('check.py');p.write_text(p.read_text().replace('[-37.3,-21.3,-29.3]','[-37.3,-21.3]').replace('2.7,13.1','2.7,13.1'))
p=P('render.py');s=p.read_text().replace("Marc-V8.1A.2.blend","Marc-Office.blend").replace("o.location.z+=12","o.location.z+=17").replace("o.location.z+=4","o.location.z+=11").replace("o.location.z+=11\naim((-130","o.location.z+=11\naim((-130");p.write_text(s)
