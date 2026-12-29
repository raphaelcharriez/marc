from math import *
def gesture(t):
 def beat(c,w):return exp(-((t-c)/w)**2)
 p=beat(.65,.10)+.79*beat(.96,.095)+.48*beat(1.25,.1)
 return 3.7*p-1.4*beat(.35,.14)-.65*beat(1.56,.18),-5*beat(.5,.29)+4*beat(1.22,.41),1-.88*min(1,p*1.4),p
