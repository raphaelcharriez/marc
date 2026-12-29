import brain_server as core, tempfile,sys,threading,http.client,ssl,json,uuid
from pathlib import Path
with tempfile.TemporaryDirectory() as tmp:
 folder=Path(tmp)
 ctx,token=core.wifi("127.0.0.1",folder)
 server=core.ThreadingHTTPServer(("127.0.0.1",0),core.Server)
 server.token=token
 model=folder/'stub'
 model.write_text("""#!/bin/sh
echo '{"text":"hello","mood":"Happy"}'
""")
 model.chmod(0o700)
 server.brain=str(model)
 server.socket=ctx.wrap_socket(server.socket,server_side=True,do_handshake_on_connect=False)
 threading.Thread(target=server.serve_forever,daemon=True).start()
 trust=ssl.create_default_context(cafile=str(folder/'cert.pem'))
 def request(event,auth=token):
  c=http.client.HTTPSConnection('127.0.0.1',server.server_port,context=trust,timeout=3)
  c.request('POST','/events',json.dumps(event),{'Content-Type':'application/json','Authorization':'Bearer '+auth})
  r=c.getresponse();status=r.status;r.read();c.close();return status
 event=dict(id=str(uuid.uuid4()),kind='conversation.request',version=1,robot='marc',payload=dict(latest='test'))
 assert request(event,'invalid')==403
 assert request(dict(event,kind='motor'))==400
 assert request(event)==200
 assert request(event)==409
 assert core.counts['inferences']==1
 status=dict(version=1,kind="status.snapshot",robot="marc",status=dict(temp=32.6,battery=63,ble=True,notes=1,mood="Happy",private="never retain"))
 assert request(status,'invalid')==403 and request(status)==200
 assert core.counts['inferences']==1 and core.telemetry.phone['battery']==63
 assert 'private' not in core.telemetry.phone
 c=http.client.HTTPSConnection('127.0.0.1',server.server_port,context=trust,timeout=3)
 c.request('GET','/overview')
 assert c.getresponse().status==403
 c.close()
 print("PASS synthetic phone snapshot, no inference, private fields dropped and remote dashboard denied")
 server.shutdown();server.server_close()
 print('PASS loopback TLS, token, unsupported event, duplicate rejection')
