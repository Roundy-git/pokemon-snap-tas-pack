from smooth import *
from fin import seq,fmt
import pickle
C=pickle.load(open('/tmp/w/bz/s3_1.p','rb'))[0]; m=C['q4']; ph=m['F']+232; v=srun(**m)[:ph+1-S0]
g=(L[:S0]+[fmt(*q) for q in v]+L[1569:])[:2207]+[fmt(*q) for q in seq([(10,3,'B',0,0),(60,4,'',0,-100),(85,4,'',0,-100),(120,3,'A',0,0)]+[(f,3,'A',0,0) for f in range(200,2001,60)],2200)]
out='/mnt/project-files/pokemon/snorlax/bizhawk/Snorlax4080.bk2'; mkbk2.write(out,g); print(len(g),ph)
xs=[parse(l) for l in g[1400:ph+1]]; print('peak stick x',max(abs(q[1]) for q in xs),'y',max(abs(q[2]) for q in xs),'biggest change per frame',max(abs(a[1]-b[1]) for a,b in zip(xs,xs[1:]))); print([(1400+i,q) for i,q in enumerate(xs) if q[1] or q[2]][::6])
