"""One explicit trial per press. Reuse P2 guards and trajectories."""
from pathlib import Path
import time,csv,json,hashlib,io,argparse
import marc
from contextlib import ExitStack
ROOT=Path(__file__).resolve().parent
def save(folder,name,data,center,source):
    h=hashlib.sha256(data).hexdigest()
    dest=folder/(time.strftime('%Y%m%d-%H%M%S-')+name+'-'+str(time.time_ns())[-8:])
    dest.mkdir()
    (dest/'trace.csv').write_bytes(data)
    (dest/'meta.json').write_text(json.dumps(dict(move=name,center=center,origin=source,sha256=h,fixture='P2-lockout'),indent=2))
    print(dest)
def demo():
    from test_bench import Rig
    for name in marc.MOVES:
        save(ROOT/'demo',name,Rig().play(name).encode(),2012 if name!='wheel' else None,'synthetic')
def capture():
    import serial
    p=argparse.ArgumentParser()
    p.add_argument('move',choices=marc.MOVES)
    p.add_argument('--drive',required=True)
    p.add_argument('--servo')
    p.add_argument('--center',type=int)
    p.add_argument('--armed',action='store_true',required=True)
    a=p.parse_args()
    if a.move=='wheel':
        if a.servo or a.center is not None:p.error('Wheel test requires servo disconnected')
    elif not a.servo or a.servo==a.drive or a.center is None:p.error('Distinct adapter and measured center required')
    trace=io.StringIO()
    with ExitStack() as stack:
        def port(path,rate):
            link=stack.enter_context(serial.Serial(path,rate,timeout=.06,write_timeout=.05))
            link.reset_input_buffer()
            return link
        d=port(a.drive,115200)
        s=marc.Servo(port(a.servo,1000000)) if a.servo else None
        try:marc.run(d,s,a.move,a.center,csv.writer(trace))
        except BaseException:
            (ROOT/'hardware'/('aborted-'+str(time.time_ns())+'.csv')).write_text(trace.getvalue())
            raise
    save(ROOT/'hardware',a.move,trace.getvalue().encode(),a.center,'bench')
if __name__=='__main__':capture()
