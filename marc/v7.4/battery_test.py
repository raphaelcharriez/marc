exec(open('../../../v7.4/fit.py').read().split('with open(out/')[0])
cells={'Main':(1.9,[(-25,-3,-1),(-26,-3,-3)])}
# provisional lead exit from center of the pack's front edge
cells={'Main':(1.9,[(-30,-3.3,-10.2),(-33,-3.3,-10.2),(-37,-3.3,-8)]),'Sense':(1.5,[(-29.6,3,-6),(-29.6,3,0),(-26,3,5),(-21.6,3,5)])}
for n,(r,p) in cells.items():report('lead',n,line(p,r),{**fixed,**{k:line(v,u) for k,(u,v) in powerpaths.items()}})
