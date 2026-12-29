import unittest, io, csv, struct
from marc import *
from feather.drive import Drive

class Rig:
    def __init__(self):
        self.t=0
        self.drive=Drive()
        self.rpm=self.count=0.
        self.goal=self.pos=2012
        self.active=False
        self.servo=Servo(self)
        self.release=99
        self.stuck=False
        self.bad=False
        self.frozen=False
        self.both=False
        self.sign=1
        self.writes=[]
    def hold(self):
        return .1<=self.t<self.release
    def advance(self,elapsed):
        for _ in range(25):
            h=elapsed/25
            self.t+=h
            v=self.drive.update(self.t,self.hold(),round(self.count))
            self.rpm+=(v*83-self.rpm)*min(1,h/.055)
            if not self.stuck:self.count+=self.sign*self.rpm*2527.08*h/60
            if self.active and not self.frozen:
                self.pos+=max(-60*h,min(60*h,self.goal-self.pos))
            self.both |= bool(v and abs(self.pos-2012)>2)
    def write(self,b):
        if b[:2]!=b'\xff\xff':
            self.line=self.drive.command(b.decode().strip(),self.t,self.hold(),round(self.count)).encode()
            return
        assert sum(b[2:])%256==255 and b[3]==len(b)-4
        addr=b[5];data=b[6:-1]
        resp=b''
        if b[4]==2:
            resp={42:struct.pack('<H',self.goal),9:bytes.fromhex('0000ff0f'),33:b'\0',56:struct.pack('<H4xBB2x',round(self.pos),120,26)}[addr]
            assert len(resp)==data[0]
        else:
            self.writes.append(addr)
            if addr==40:self.active=bool(data[0])
            elif addr==42:self.goal=struct.unpack('<HHH',data)[0]
            else:raise AssertionError
        self.reply=packet(0,resp)
        if self.bad and self.active and addr==56:self.reply=self.reply[:-1]+bytes([self.reply[-1]^1])
    def read(self,n):return self.reply
    def readline(self):return self.line
    def play(self,name='peek',center=2012):
        rows=io.StringIO()
        run(self,self.servo if name!='wheel' else None,name,center,csv.writer(rows),lambda:self.t,self.advance)
        return rows.getvalue()

class Checks(unittest.TestCase):
    def test_vendor(self):
        self.assertEqual(packet(2,b'\x38\x02').hex(),'ffff0104023802be')
        self.assertEqual(packet(3,bytes.fromhex('2a00000000e803')).hex(),'ffff0109032a00000000e803dd')
    def test_all(self):
        for name in MOVES:
            r=Rig();data=r.play(name)
            self.assertFalse(r.active or r.drive.duty)
            self.assertEqual(r.both,name in ('peek','giggle'))
            self.assertGreater(len(data.splitlines()),30)
            self.assertTrue(set(r.writes)<={40,42})
    def test_interrupts(self):
        for field,value in [('release',.7),('bad',True),('frozen',True),('stuck',True),('sign',-1)]:
            r=Rig();setattr(r,field,value)
            with self.assertRaises(RuntimeError):r.play()
            self.assertFalse(r.active or r.drive.duty)
    def test_timeout(self):
        d=Drive();d.command('ARM',0,True,0);d.command('V 1 12',0,True,0)
        self.assertGreater(d.update(.04,True,0),0)
        self.assertEqual(d.update(.23,True,0),0)
        self.assertEqual(d.state,'TIMEOUT')
    def test_center(self):
        r=Rig()
        with self.assertRaises(RuntimeError):r.play(center=2048)
        self.assertFalse(r.active or r.drive.duty)
    def test_limits(self):
        for msg in ['V 1 19','V 2 4','V 1 -99']:
            d=Drive();d.command('ARM',0,True,0);d.command(msg,.01,True,0)
            self.assertEqual(d.state,'REJECT')
if __name__=='__main__':unittest.main()
