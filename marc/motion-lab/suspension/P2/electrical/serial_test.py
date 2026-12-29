# Exercise the real serial transport with two local pseudoterminals.
import os, pty, threading, serial
from test_bench import Rig
from marc import *
def main():
    r=Rig()
    pairs=[pty.openpty(),pty.openpty()]
    ports=[serial.Serial(os.ttyname(b),rate,timeout=.06,write_timeout=.05)
           for (a,b),rate in zip(pairs,[115200,115200])]
    def service(i):
        buf=b''
        while True:
            fd=pairs[i][0]
            try: buf+=os.read(fd,100)
            except OSError:return
            while True:
                if not i:
                    if b'\n' not in buf:break
                    n=buf.index(b'\n')+1
                else:
                    if len(buf)<4 or len(buf)<buf[3]+4:break
                    n=buf[3]+4
                r.write(buf[:n]);buf=buf[n:]
                os.write(fd,r.reply if i else r.line)
    for i in (0,1):threading.Thread(target=service,args=(i,),daemon=True).start()
    try:
        with open('simulated-peek.csv','w') as f:
            run(ports[0],Servo(ports[1]),'peek',2012,csv.writer(f),lambda:r.t,r.advance)
        assert r.both and not r.active and r.drive.duty==0
        print('PASS: paired serial simulation, simultaneous motion and shutdown')
    finally:
        for p in ports:p.close()
        for a,b in pairs:os.close(b)
if __name__=='__main__':main()
