"""P2 bench. No device opens without explicit port arguments."""
import argparse, csv, math, time, struct
from contextlib import ExitStack

def require(ok,msg):
    if not ok:
        raise RuntimeError(msg)

def packet(op,body):
    d = bytes([1,len(body)+2,op])+body
    return b'\xff\xff'+d+bytes([(~sum(d))&255])

def u16(b):
    return int.from_bytes(b,'little')

class Servo:
    def __init__(self,port):
        self.port = port

    def exchange(self,op,data,n):
        self.port.write(packet(op,data))
        r=self.port.read(n+6)
        require(len(r)==n+6 and r[:4]==bytes([255,255,1,n+2])
                and sum(r[2:])%256==255 and r[4]==0,
                'Servo timeout, wrong ID, checksum or status '+r.hex())
        return r[5:-1]

    def read(self,addr,n):
        return self.exchange(2,bytes([addr,n]),n)

    def write(self,addr,data):
        require((addr,len(data)) in [(40,1),(42,6)], 'RAM write refused')
        self.exchange(3,bytes([addr])+data,0)

    def status(self):
        d=self.read(56,10)
        pos,volts,temp,flags=u16(d[:2]),d[6]/10,d[7],d[9]
        require(pos<4096 and not flags and 9<=volts<=12.6 and temp<50,
                f'Servo guard: {pos} ticks {volts} V {temp} C flags {flags}')
        return pos,volts,temp

    def check(self,center):
        require(self.read(33,1)==b'\x00','Position mode required')
        limits=self.read(9,4)
        require(24<=center<=4071 and u16(limits[:2])<=center-20
                and u16(limits[2:])>=center+20,'Center/angle limits invalid')
        pos=self.status()[0]
        require(abs(pos-center)<=4,'Outside measured neutral window')
        self.center=center
        return pos

    def goal(self,tick):
        require(abs(tick-self.center)<=17,'Rocker command out of range')
        self.write(42,struct.pack('<HHH',tick,0,60))

    def torque(self,on):
        self.write(40,bytes([int(on)]))

def feather(port,line):
    port.write((line+'\n').encode())
    fields=port.readline().decode().split()
    require(len(fields)==7 and fields[0]=='P2','Wrong Feather port or no response')
    return fields[1],*map(int,fields[2:])

# seconds, shaft rpm, signed offset in 4096-count servo ticks
MOVES={
 'wheel':[(0,0,0),(.35,10,0),(.8,10,0),(1.15,0,0),(1.7,0,0)],
 'nod':[(0,0,0),(.55,0,10),(1.1,0,0),(1.65,0,-10),(2.2,0,0),(2.6,0,0)],
 'peek':[(0,0,0),(.45,12,9),(.85,12,12),(1.3,0,0),(1.95,0,0),(2.4,-12,-10),(2.8,-12,-10),(3.25,0,0),(3.8,0,0)],
 'giggle':[(0,0,0),(.4,10,9),(.85,14,-9),(1.3,10,9),(1.75,14,-9),(2.2,10,8),(2.65,0,0),(3.2,0,0)]
}
def pose(name,t):
    a=MOVES[name]
    for (t0,r0,h0),(t1,r1,h1) in zip(a,a[1:]):
        if t<=t1:
            f=(1-math.cos(math.pi*(t-t0)/(t1-t0)))/2
            v=round(r0+f*(r1-r0))
            return (v if abs(v)>=7 else 0),round(h0+f*(h1-h0))
    return 0,0

def stop(d,s):
    errors=[]
    for label,action in [('drive',lambda:require(feather(d,'STOP')[0]=='IDLE','Drive stop not confirmed')),('rocker',lambda:s.torque(False))]:
        if (d if label=='drive' else s) is not None:
            try:action()
            except Exception as e:errors.append((label,str(e)))
    if errors:raise RuntimeError('CUT MOTOR AND SERVO POWER. Stop unconfirmed '+str(errors))

def run(d,s,name,center,writer,clock=time.monotonic,sleep=time.sleep):
    writer.writerow('seconds target_rpm measured_rpm encoder duty target_ticks actual_ticks volts temp_C'.split())
    try:
        require(feather(d,'STOP')[:2]==('IDLE',0),'Release D12 before starting')
        if s:
            s.check(center)
            s.torque(False)
        print('Hold D12 button within 8 seconds. Release to stop.',flush=True)
        deadline=clock()+8
        while feather(d,'P')[1]!=1:
            require(clock()<deadline,'Arm expired')
            sleep(.05)
        require(feather(d,'ARM')[:2]==('RUN',1),'Arm rejected')
        if s:
            actual=s.check(center)
            s.goal(actual)
            require(u16(s.read(42,2))==actual,'Servo target readback mismatch')
            require(feather(d,'P')[:2]==('RUN',1),'Button released')
            s.torque(True)
        start=last=clock()
        seq=0
        prev=center
        while True:
            now=clock()
            require(now-last<.16,'Host loop delay')
            last=now
            t=now-start
            v,offset=pose(name,t)
            seq+=1
            state,held,ack,count,speed,pwm=feather(d,f'V {seq} {v}')
            require((state,held,ack)==('RUN',1,seq),'Drive stopped: '+state)
            actual=volts=temp=target=''
            if s:
                actual,volts,temp=s.status()
                require(abs(actual-center)<=21 and abs(actual-prev)<=8,'Rocker tracking error')
                target=center+offset
                s.goal(target)
                prev=target
            writer.writerow([round(t,3),v,speed/10,count,pwm/1000,target,actual,volts,temp])
            if t>=MOVES[name][-1][0]:
                if s:require(abs(actual-center)<=4,'Neutral return failed')
                break
            sleep(max(0,.05-(clock()-now)))
    finally:
        stop(d,s)

def main():
    import serial,serial.tools.list_ports
    p=argparse.ArgumentParser()
    p.add_argument('action',choices=['ports','inspect','stop',*MOVES])
    p.add_argument('--drive')
    p.add_argument('--servo')
    p.add_argument('--center',type=int)
    p.add_argument('--armed',action='store_true')
    a=p.parse_args()
    if a.action=='ports':
        for x in serial.tools.list_ports.comports():print(x.device,x.description)
        return
    require(a.drive or a.servo,'Specify a port')
    require(a.drive!=a.servo,'Ports must differ')
    if a.action in MOVES:
        require(a.armed and a.drive,'Motion requires --drive and --armed')
        if a.action!='wheel':require(a.servo and a.center is not None,'Need --servo and measured --center')
        else:require(not a.servo,'Disconnect servo for wheel test')
    with ExitStack() as stack:
        def link(path,baud):
            port=stack.enter_context(serial.Serial(path,baud,timeout=.06,write_timeout=.05))
            port.reset_input_buffer()
            return port
        d=link(a.drive,115200) if a.drive else None
        s=Servo(link(a.servo,1000000)) if a.servo else None
        if a.action=='stop':
            stop(d,s)
        elif a.action=='inspect':
            if d:print('Drive',feather(d,'P'))
            if s:print('Position, V, C',s.status(),'mode',s.read(33,1)[0],'torque',s.read(40,1)[0])
        else:
            with open(time.strftime('%Y%m%d-%H%M%S-')+a.action+'.csv','x',newline='') as f:
                run(d,s,a.action,a.center,csv.writer(f))
if __name__=='__main__':
    main()
