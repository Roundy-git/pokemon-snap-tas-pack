from B import *
g=G('sts',60)
for n in ('A1','B1_106_161','D3_106_161_116','Zy1'): g.load(n); g.e.c={}; c=cart(g.e); print('state',n,g.T,c['blk']+c['p'],c['lat'],hex(g.e.w(0x80040F40)))
g.e.close()
