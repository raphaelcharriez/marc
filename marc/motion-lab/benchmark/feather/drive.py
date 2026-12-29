# Shared by CircuitPython and the host regression tests.
class Drive:
    def __init__(self):
        self.state = "IDLE"
        self.rpm = self.target = self.duty = self.integral = 0
        self.last = self.pos = self.rx = self.motion = self.start = 0
        self.seq = 0

    def halt(self, reason):
        self.state = reason
        self.duty = self.target = self.integral = 0

    def command(self, line, now, held, count):
        if line == "STOP":
            self.halt("IDLE")
        elif line == "ARM" and held and self.state == "IDLE":
            self.state = "RUN"
            self.last = self.rx = self.motion = self.start = now
            self.pos = count
            self.seq = self.rpm = 0
        elif line.startswith("V ") and self.state == "RUN":
            _, seq, v = line.split()
            v = int(v)
            if int(seq) != self.seq+1 or abs(v)>18 or not held or now-self.rx>.22:
                self.halt("REJECT")
            else:
                if v*self.target < 0 or not self.target:
                    self.integral = 0
                    self.motion = now
                if not v:
                    self.duty = self.integral = 0
                self.target = v
                self.seq += 1
                self.rx = now
        elif line != "P":
            self.halt("REJECT")
        return "P2 %s %d %d %d %d %d\n" % (self.state,held,self.seq,count,round(self.rpm*10),round(self.duty*1000))

    def update(self, now, held, count):
        if self.state != "RUN":
            return 0
        if not held or now-self.rx>.22 or now-self.start>7 or now<self.rx:
            self.halt("TIMEOUT" if held else "RELEASE")
            return 0
        dt = now-self.last
        if dt < .025:
            return self.duty
        delta = count-self.pos
        self.pos,self.last = count,now
        self.rpm = delta*60/(2527.08*dt)
        if abs(self.rpm)>40:
            self.halt("FAST")
        elif not self.target:
            self.duty = 0
        elif self.target*self.rpm < -4*abs(self.target):
            self.halt("DIRECTION")
        elif abs(self.rpm)<2 and now-self.motion>.18:
            self.halt("STALL")
        else:
            if abs(self.rpm)>=2:
                self.motion = now
            sign = 1 if self.target>0 else -1
            err = abs(self.target)-sign*self.rpm
            self.integral = min(.09,max(-.05,self.integral+.08*dt*err))
            self.duty = sign*max(0,min(.38,.055+abs(self.target)/83+.006*err+self.integral))
        return self.duty
