"""Marc Robot Core. HTTP on loopback, optional dedicated HTTPS receiver."""
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
import telemetry
import argparse,collections,hmac,ipaddress,json,secrets,ssl,subprocess,threading,time,uuid,os
root=Path(__file__).resolve().parent
address='127.0.0.1:17851'
lock=threading.Lock()
slot=threading.BoundedSemaphore(1)
counts=collections.Counter()
recent=collections.deque(maxlen=128)
def metric(k,n=1):
 with lock:counts[k]+=n
def handle(event,brain,source='Mac'):
 if isinstance(event,dict) and event.get('kind')=='status.snapshot' and event.get('robot')=='marc' and event.get('version')==1:
  if not telemetry.update(event.get('status'),source):return 400,{}
  telemetry.record('Phone snapshot',source)
  return 200,{'kind':'status.ack'}
 if not isinstance(event,dict) or event.get('version')!=1 or event.get('robot')!='marc' or event.get('kind')!='conversation.request':
  return 400,{}
 try:
  key=uuid.UUID(event['id'])
  data=event['payload']
  if not isinstance(data,dict) or not isinstance(data.get('latest'),str) or not 0<len(data['latest'].strip())<=300:return 400,{}
  raw=json.dumps(data,ensure_ascii=False).encode()
 except (KeyError,TypeError,ValueError,AttributeError):return 400,{}
 if not slot.acquire(False):
  metric('busy');return 429,{}
 try:
  if key in recent:
   metric('duplicates');return 409,{}
  recent.append(key)
  if 'status' in event:telemetry.update(event['status'],source)
  metric('inferences');start=time.monotonic()
  result=subprocess.run([brain],input=raw,capture_output=True,timeout=30)
  if result.returncode:raise ValueError()
  reply=json.loads(result.stdout)
  if not isinstance(reply,dict) or not isinstance(reply.get('text'),str) or not isinstance(reply.get('mood'),str):raise ValueError()
  duration=round((time.monotonic()-start)*1000)
  telemetry.record('AI reply',source,duration,reply['mood'])
  metric('replies');metric('model_ms',duration)
  return 200,dict(id=event['id'],kind='conversation.reply',version=1,reply=reply,elapsed=duration)
 except (OSError,ValueError,subprocess.TimeoutExpired):
  telemetry.record('Model unavailable',source);metric('errors');return 503,{}
 finally:slot.release()
class Server(BaseHTTPRequestHandler):
 def log_message(self,*args):pass
 def setup(self):
  self.request.settimeout(10)
  super().setup()
 def send(self,status,data=None,kind='application/json'):
  if not isinstance(data,bytes):data=json.dumps(data or {}).encode()
  self.send_response(status)
  for k,v in [('Content-Type',kind+'; charset=utf-8'),('Content-Length',str(len(data))),('Cache-Control','no-store'),('X-Frame-Options','DENY'),('X-Content-Type-Options','nosniff')]:self.send_header(k,v)
  self.end_headers();self.wfile.write(data)
 def do_GET(self):
  if self.server.token or self.headers.get('Host')!=address:return self.send(403)
  if self.path in ['/dashboard','/Marc.png','/overview']:
   if self.path=='/overview':
    with lock:totals=dict(counts)
    return self.send(200,telemetry.snapshot(totals,slot.locked() if hasattr(slot,'locked') else totals.get('inferences',0)>totals.get('replies',0)+totals.get('errors',0)))
   if self.path=='/Marc.png':return self.send(200,(root/'Marc.png').read_bytes(),'image/png')
   return self.send(200,(root/'Dashboard.html').read_bytes(),'text/html')
  if self.path=='/stats':
   with lock:snapshot=dict(counts)
   return self.send(200,snapshot)
  if self.path!='/':return self.send(404)
  self.send(200,(root/'Marc-Face.html').read_bytes(),'text/html')
 def do_POST(self):
  if self.path!='/events' or self.headers.get_content_type()!='application/json':return self.send(400)
  if self.server.token:
   if not hmac.compare_digest(self.headers.get('Authorization','').encode(),('Bearer '+self.server.token).encode()):return self.send(403)
  elif self.headers.get('Host')!=address or self.headers.get('Origin') not in [None,'http://'+address] or self.headers.get('X-Marc-Local')!='1':return self.send(403)
  try:
   n=int(self.headers.get('Content-Length','0'))
   if not 0<n<=18000:return self.send(413)
   event=json.loads(self.rfile.read(n));metric('request_bytes',n)
  except (ValueError,OSError,RecursionError):return self.send(400)
  source='Wi-Fi' if self.server.token else 'USB' if self.headers.get('X-Marc-Client')=='android' else 'Mac'
  self.send(*handle(event,self.server.brain,source))
def wifi(ip,folder):
 addr=ipaddress.IPv4Address(ip)
 if not (addr.is_loopback or any(addr in ipaddress.ip_network(x) for x in ['10.0.0.0/8','172.16.0.0/12','192.168.0.0/16'])):raise ValueError('Use the private IPv4 address of this Mac')
 folder.mkdir(mode=0o700,parents=True,exist_ok=True)
 key=folder/'key.pem';cert=folder/'cert.pem';profile=folder/'Marc-pair.json'
 if not profile.exists() or not cert.exists() or not key.exists() or json.loads(profile.read_text())['ip']!=ip:
  subprocess.run(['openssl','req','-x509','-newkey','rsa:2048','-nodes','-days','180','-keyout',str(key),'-out',str(cert),'-subj','/CN=MarcCore','-addext','subjectAltName=IP:'+ip,'-addext','basicConstraints=critical,CA:TRUE'],check=True,stderr=subprocess.PIPE)
  profile.write_text(json.dumps(dict(ip=ip,token=secrets.token_hex(32),certificate=cert.read_text())))
  profile.chmod(0o600);key.chmod(0o600)
 ctx=ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER);ctx.load_cert_chain(cert,key)
 return ctx,json.loads(profile.read_text())['token']
def serve(brain,ip=None,folder=None):
 local=ThreadingHTTPServer(('127.0.0.1',17851),Server);local.token=None;local.brain=brain
 if ip:
  ctx,token=wifi(ip,folder)
  lan=ThreadingHTTPServer((ip,17852),Server)
  lan.brain=brain;lan.token=token;lan.socket=ctx.wrap_socket(lan.socket,server_side=True,do_handshake_on_connect=False)
  threading.Thread(target=lan.serve_forever,daemon=True).start()
  print('Private phone profile:',folder/'Marc-pair.json',flush=True)
 print('Marc at http://'+address+' · Control-C to stop.',flush=True)
 try:local.serve_forever()
 except KeyboardInterrupt:pass
 finally:
  local.server_close()
  if ip:lan.shutdown();lan.server_close()
if __name__=='__main__':
 parser=argparse.ArgumentParser();parser.add_argument('brain');parser.add_argument('--wifi')
 args=parser.parse_args()
 serve(args.brain,args.wifi,Path.home()/'Library/Application Support/MarcCore')
