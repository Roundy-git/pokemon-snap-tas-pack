from jg import *
I=icy(); I=I[1:] if I[0][0]=='' and len(I)==7076 else I
K=int(sys.argv[1]); sh=int(sys.argv[2]); g=JG('root',112,movie='/srv/bz/w/orig.bk2'); t0=time.time(); g.e.load('/srv/jp/ic900.State'); g.inp=I[:900]
import csv
ref={}
from jrd import rows
for n in range(900,K):
    g.step(*I[n+sh])
    if n%400==0: print(n,g.T(),round(g.cart()['m'],4),round(time.time()-t0),round(g.err,3),flush=True)
    if n+1 in(3060,3100,3120): g.save('i%d'%(n+1)); print('saved',n+1,g.T(),g.cart(),g.err,(g.z.blk,g.z.m),len(g.inp))
g.e.close()
