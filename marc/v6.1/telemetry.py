"""In-memory status only. Never retain event payloads or prompts."""
from collections import deque
from threading import Lock
from time import time
started=time()
lock=Lock()
history=deque(maxlen=50)
phone=None
moods='Happy Giggle Curious Love Sleepy Surprise Sad Excited Sneeze Yawn Dance Idle'.split()
def valid_mood(v):
 return v if v in moods else None
def record(kind,source,ms=None,mood=None):
 with lock:
  history.appendleft(dict(at=time(),kind=kind,source=source,ms=ms,mood=valid_mood(mood)))
def update(data,source):
 global phone
 if not isinstance(data,dict) or source=='Mac':return False
 def num(k,a,b):
  v=data.get(k)
  return v if type(v) in (float,int) and a<=v<=b else None
 sample=dict(at=time(),source=source,battery=num('battery',0,100),temp=num('temp',-30,100),
   mood=valid_mood(data.get('mood')),notes=num('notes',0,10),charging=data.get('charging') if type(data.get('charging'))==bool else None,
   ble=data.get('ble') is True)
 if sample['battery'] is None and sample['temp'] is None:return False
 with lock:phone=sample
 return True
def snapshot(counts,busy):
 with lock:return dict(start=started,now=time(),history=list(history),phone=phone,counts=counts,busy=busy)
