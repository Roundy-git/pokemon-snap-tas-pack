import sys; a0=sys.argv; sys.argv=['x','0']
from b1 import *
sys.argv=['x']; from fin import seq
v=tail(179,374)[:F+232+1-S1]; ph=F+232
g=pre[:S1]+[fmt(*q) for q in v]+L[1569:]; g=g[:ph+666]+[fmt(*q) for q in seq([(10,3,'B',0,0),(60,4,'',0,-100),(85,4,'',0,-100),(120,3,'A',0,0)]+[(f,3,'A',0,0) for f in range(200,2001,60)],2200)]
out='/mnt/project-files/pokemon/snorlax/bizhawk/Snorlax4080-simple.bk2'; mkbk2.write(out,g); print(len(g),ph)
p=None
for i,l in enumerate(g[:ph+1]):
    b,x,y=parse(l)
    if b!=p: print(i,b,end='; ')
    p=b
xs=[parse(l) for l in g[1300:ph+1]]; print('\npeak stick',max(abs(q[1]) for q in xs),max(abs(q[2]) for q in xs))
