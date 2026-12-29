import sys; sys.argv=['x']
from nb3 import *
from fin import seq
F=3632; ph=F+232; v=tail(F,185,1178)[:ph+1-S1]
g=pre[:S1]+[fmt(*q) for q in v]+L[1569:]; g=g[:ph+666]+[fmt(*q) for q in seq([(10,3,'B',0,0),(60,4,'',0,-100),(85,4,'',0,-100),(120,3,'A',0,0)]+[(f,3,'A',0,0) for f in range(200,2001,60)],2200)]
out='/mnt/project-files/pokemon/snorlax/bizhawk/Snorlax4080-noboost.bk2'; mkbk2.write(out,g); print(len(g),ph)
p=None
for i,l in enumerate(g[:ph+1]):
    b,x,y=parse(l); k=(b,bool(x or y))
    if k!=p: print(i,b,'stick' if k[1] else '',end='; ')
    p=k
xs=[parse(l) for l in g[:ph+1]]; print('\npeak stick',max(abs(q[1]) for q in xs),max(abs(q[2]) for q in xs))
