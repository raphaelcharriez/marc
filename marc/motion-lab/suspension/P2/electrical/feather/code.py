import board, digitalio, pwmio, rotaryio, usb_cdc, time, microcontroller, watchdog
from drive import Drive

def output(pin):
    p = digitalio.DigitalInOut(pin)
    p.switch_to_output(value=False)
    return p

enable = output(board.D11)
forward = pwmio.PWMOut(board.D5,frequency=16000,duty_cycle=0)
reverse = pwmio.PWMOut(board.D6,frequency=16000,duty_cycle=0)
button = digitalio.DigitalInOut(board.D12)
button.switch_to_input(pull=digitalio.Pull.UP)
encoder = rotaryio.IncrementalEncoder(board.D9,board.D10,divisor=1)
port = usb_cdc.data
port.timeout = 0
port.write_timeout = .01
motor = Drive()
buf = b""
def apply(v):
    if not v:
        enable.value = False
        forward.duty_cycle = reverse.duty_cycle = 0
        return
    off, on = (reverse,forward) if v>0 else (forward,reverse)
    off.duty_cycle = 0
    on.duty_cycle = int(abs(v)*65535)
    enable.value = True

wd = microcontroller.watchdog
wd.timeout = 2
wd.mode = watchdog.WatchDogMode.RESET
try:
    while True:
        wd.feed()
        now = time.monotonic()
        held = not button.value
        count = encoder.position
        if not port.connected:
            motor.halt("IDLE")
            buf = b""
        apply(motor.update(now,held,count))
        if port.connected and port.in_waiting:
            buf += port.read(min(64,port.in_waiting)) or b""
            while b"\n" in buf:
                raw,buf = buf.split(b"\n",1)
                try:
                    reply = motor.command(raw.decode().strip(),now,held,count)
                except (ValueError,UnicodeError):
                    motor.halt("BAD")
                    reply = "ERR\n"
                apply(motor.duty)
                port.write(reply.encode())
            if len(buf)>48:
                buf = b""
                motor.halt("BAD")
                apply(0)
        time.sleep(.002)
finally:
    apply(0)
