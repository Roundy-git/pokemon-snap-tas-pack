from ride import *
g=G('d2',60)
for s in ('b1','r1a','k0'):
    g.load(s); print(s,g.z.blk,g.z.m,g.z.cp,g.z.eye[:],g.z.thr); c=g.cart(); print(c); g.e.step(); print(g.cart()['m']); g.e.step(); print(g.cart()['m'])
g.e.close()
