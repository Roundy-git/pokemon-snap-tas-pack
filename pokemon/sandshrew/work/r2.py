from ss import *
import itertools
# which cart places can hit each Geodude: plain or dashing, view forward / right
C1=[(p[0],p[1]+84.5,p[2]) for p in GP]
for cp0 in (.5,1.0):
    q=co.start(SW); 
    while q.blk<1: co.step(q,0x10,0,0)
    q.cp=cp0; last=0
    while q.m<.62:
        co.step(q,0,0,0)
        if q.m>=last:
            last+=.04; o=[]
            for nm,seq in (('f',[]),('fR',[(0x10,40)]),('r',[(1,1),(0,16)]),('rR',[(1,1),(0x10,45)])):
                z=cpy(q)
                for b,n in seq:
                    for _ in range(n): co.step(z,b,0,0)
                if z.blk!=1: continue
                o.append((nm,'%.2f'%z.m,[round(reach(z,c,85)[0]) for c in C1]))
            print('cp',cp0,'m %.2f'%q.m,o)
