from math import radians,sin,cos,dist
def line(points,r):
 balls=[M.sphere(r,12).translate(p) for p in points]
 return M.batch_boolean([(a+b).hull() for a,b in zip(balls,balls[1:])],md.OpType.Add)
def paths(k,z,a):
 t=radians(a)
 def armpt(x,y,h):return (28+(x-28)*cos(t)+h*sin(t),y*k,z-(x-28)*sin(t)+h*cos(t))
 return {'Motor'+str(k):(1.45,[armpt(-18,23.9,0),armpt(-15,22.4,0),(-7,21.6*k,2.2),(-2,22*k,8),(2,21*k,14),(3,24*k,16)]),
 'Servo'+str(k):(1.35,[(42,k*7.5,z),(46,k*4.3,z),(54,k*2.7,-1),(76,k*2.7,-1)])}
powerpaths={'Feed':(1.95,[(-33,24,-1),(-37,19,6),(-37,-16,8),(-27,-17,5),(-12,-17,6),(24,-17,6),(33,-15,6),(35,-7,4),(37,0,-7),(76,0,-7)]),
'Link':(1.6,[(-36,-1.8,-2),(-39,-1,-3),(-39,15,-5),(-37,18,-7)])}
