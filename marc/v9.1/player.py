from discover import *
import base64
d=np.load('bank.npz');v=np.load('variants.npz')
p=d['p'];ids=[54,140,284,312,307,196]
clips=[dict(id=k,frames=[],stats=[]) for k in ids]
with open('Moves.csv','w') as f:
 w=csv.writer(f,lineterminator='\n')
 w.writerow('id pitch_scale wheel_scale friction path_m yaw_rad pitch_rad neck_rad displacement_m yaw_span pitch_span neck_span radius_m gap_m peak_Nm motor_A x_span y_span final_yaw peak_joint_deg lift_ms tilt_deg speed_deg_s'.split())
 for scale in [1,.27,.34,.40]:
  exec(src.replace('.285*v',str(.285*scale)+'*v'))
  for mu in [.25,.5]:
   wh=1 if scale==1 else .41
   F=d['a' if mu==.25 else 'b'] if scale==1 else v[str((scale,mu))]
   for k,r in enumerate(F):w.writerow([k,scale,wh,mu,*r.round(7)])
   if scale not in [1,.34]:continue
   q,A=run(1,mu,wheel_scale=wh)(p[ids])
   assert np.allclose(F[ids],measure(q,A))
   for i,k in enumerate(ids):
    if (i==5)!=(scale==.34):continue
    clips[i]['stats'].append(F[k].tolist())
    clips[i]['frames'].append(np.rint(q[i,::5]*10000).astype(int).tolist())
root=Path('../../../lab/node_modules/three')
html=(W/'template.html').read_text().replace('V8.1A','V9.1').replace('Free play','Lift off').replace('GRAPHICS',(W/'geometry.js').read_text())
out=[]
for l in html.splitlines():
 if l.startswith('<details>'):l='<details><summary>3,520 trials · 319 elites · simulation only</summary><p>First five clips exceed the physical rocker envelope. Soft giggle uses reduced commands. Lift is the greatest wheel sphere clearance. The torque model clips at 0.48 N·m. Try side view and quarter speed.</p><pre>LICENSE_TEXT</pre></details>'
 if 'cards=[],names=' in l:l=l.split('names=')[0]+"names=['Kick up','Giggle fit','Air time','Twister','Dash','Soft giggle'];"
 if "$('#caption').text" in l:l=" $('#caption').textContent=task===5?'Reduced commands · V8.9 clearance candidate':'Virtual only · exceeds Marc’s ±8° envelope'"
 if "$('dl').innerHTML" in l:l=""" $('dl').innerHTML=['Wheel lift','Time above 1 mm','Rocker angle','Pitch travel','Pivot path','Peak torque','Drive RMS'].map((s,i)=>'<dt>'+s+'</dt><dd>'+[(a[9]*1000).toFixed(1)+' mm',a[16]+' ms',a[15].toFixed(1)+'°',(a[2]*57.296).toFixed(1)+'°',Math.round(a[0]*1000)+' mm',a[10].toFixed(3)+' N·m',a[11].toFixed(3)+' A'][i]+'</dd>').join('')"""
 out.append(l)
geo=(root/'examples/jsm/geometries/RoundedBoxGeometry.js').read_text().split("from 'three';")[1].split('export {')[0]
Path('Lift.html').write_text('\n'.join(out).replace('LIBRARY',base64.b64encode((root/'build/three.module.min.js').read_bytes()).decode()).replace('GEOMETRY',geo).replace('TRAJECTORIES',json.dumps(clips)).replace('LICENSE_TEXT',(root/'LICENSE').read_text()))
