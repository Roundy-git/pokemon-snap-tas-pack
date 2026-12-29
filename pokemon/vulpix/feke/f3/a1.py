from g import *
g=G('a1'); g.e.load(st('start')); g.e.c={}; t0=time.time()
while time.time()-t0<80:
    g.step('R')
    if g.z is not None and len(g.inp)%60==0: c=g.cart(); print(len(g.inp),c['T'],round(c['blk']+c['m'],4),round(g.z.blk+g.z.m,4),'err',g.err,'lag',g.lag[-6:],flush=True)
    c=g.cart()
    if c['blk']==1 and c['m']>.0 : g.save('B1'); break
print(time.time()-t0,g.mons()); g.e.close()
