from pathlib import Path
s=Path('explore.html').read_text().replace('V4.6','V4.7')
s=s.replace('<div id="drive">','''<div class="row" style="margin:0 0 12px;flex-wrap:wrap"><div class="row"><label style="margin:0"><input type="checkbox" checked id="course">Obstacle course</label><label style="margin:0"><input type="checkbox" checked id="trail">Show route</label></div><small>Switching courses resets Marc.</small></div><div id="drive">''')
s=s.replace('let travel=0',Path('course.js').read_text()+'\nlet travel=0').replace('grudge=now;returnDelay','retreat=backRoom();grudge=now;returnDelay').replace('away?180:0','away?retreat:0').replace('travel<179','travel<retreat-1')
s=s.replace('scene.add(zone)','arena=zone;scene.add(zone)').replace(' createGuide(T)\n',' createGuide(T);setupCourse(T)\n')
s=s.replace('Math.hypot(hit.x,hit.y)/263','Math.hypot(hit.x,hit.y)/(course?540:263)')
s=s.replace(' turns++',''' if(course){
  angle=turns%2?1.57:-1.57
  angle+=(Math.random()-.5)*.5
  length=524
 }
 turns++''')
s=s.replace(' let following=phase', ''' navigate()
 let detour=course&&path.length>1
 let following=phase''')
s=s.replace('let x=goal[0]-base.x,y=goal[1]-base.y','let dest=course?(path[0]||[base.x,base.y]):goal;let x=dest[0]-base.x,y=dest[1]-base.y').replace('let stop=following?','let stop=detour?0:following?').replace('if(returning&&dist<4)','if(!detour&&returning&&dist<4)').replace("else if(phase==='Exploring'&&dist","else if(!detour&&phase==='Exploring'&&dist").replace('if(following&&dist<25)','if(!detour&&following&&dist<25)').replace('if(following&&dist<100)','if(!detour&&following&&dist<100)')
s=s.replace('  base.x-=step','''  if(course&&!clear([base.x,base.y],[base.x-step*Math.cos(base.heading+angular/2),base.y-step*Math.sin(base.heading+angular/2)],hard)){step=base.v=0;routeKey=''}
  base.x-=step''')
s=s.replace("let state=phase","let state=detour?'Going around':phase").replace(' renderer.render(scene,cam)',' showCourse(T);renderer.render(scene,cam)')
s=s.replace('cam.position.set(-1250,0,1050)','cam.position.set(-1250,0,1050)').replace('Math.max(342,446/cam.aspect','Math.max(course?480:342,(course?748:446)/cam.aspect')
s=s.replace('turns=0;visited=0;selectDrive','turns=0;visited=0;routeKey="";path=[];selectDrive')
Path('course.html').write_text(s)
exec(Path('build.py').read_text().replace('studio.html','course.html').replace('Marc-Studio.html','Marc-Course.html'))
