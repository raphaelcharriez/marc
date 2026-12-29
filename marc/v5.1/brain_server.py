"""Loopback only. No prompt logs or database."""
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
import json,subprocess,threading,sys
port=17851
address=f'127.0.0.1:{port}'
brain=sys.argv[1]
slot=threading.BoundedSemaphore(1)
class Server(BaseHTTPRequestHandler):
 def log_message(self,*args): pass
 def setup(self):
  super().setup()
  self.connection.settimeout(10)
 def send(self,status,data=b'',kind='application/json'):
  self.send_response(status)
  self.send_header('Content-Type',kind+'; charset=utf-8')
  self.send_header('Cache-Control','no-store')
  self.send_header('X-Frame-Options','DENY')
  self.send_header('X-Content-Type-Options','nosniff')
  self.send_header('Content-Length',str(len(data)))
  self.end_headers()
  self.wfile.write(data)
 def do_GET(self):
  if self.headers.get('Host')!=address or self.path!='/': return self.send(404)
  self.send(200,Path(__file__).with_name('Marc-Face.html').read_bytes(),'text/html')
 def do_POST(self):
  if (self.headers.get('Host')!=address or self.path!='/reply' or
      self.headers.get('Origin') not in [None,'http://'+address] or
      self.headers.get('X-Marc-Local')!='1' or self.headers.get_content_type()!='application/json'):
   return self.send(403)
  try:
   n=int(self.headers.get('Content-Length','0'))
   if not 0<n<=18000: return self.send(413)
   data=self.rfile.read(n)
   if not isinstance(json.loads(data),dict):return self.send(400)
  except (ValueError,OSError):return self.send(400)
  if not slot.acquire(False):return self.send(429)
  try:
   result=subprocess.run([brain],input=data,capture_output=True,timeout=30)
   if result.returncode:return self.send(503)
   self.send(200,result.stdout)
  except (OSError,subprocess.TimeoutExpired):self.send(503)
  finally:slot.release()
if __name__=='__main__':
 with ThreadingHTTPServer(('127.0.0.1',port),Server) as server:
  print('Marc is ready at http://'+address+' · Press Control-C to stop.',flush=True)
  try:server.serve_forever()
  except KeyboardInterrupt:pass
