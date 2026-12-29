from g import *
g=G('t2'); g.load('s0'); t0=time.time(); last=None
while time.time()-t0<50:
    g.step('R'); 
    p=g.z.blk+g.z.m
    if len(g.inp)%25==0:
        M=g.mons(); print(len(g.inp),g.T(),round(p,4),round(g.last,3),[(m['id'],round(m['x']-500),round(m['z']-4000),round(m['yaw'],2),hex(m['an']),round(m['at'],1),hex(m['tg']),hex(m['fl'])) for m in M],flush=True)
    if p>.98 and last is None: g.save('b0end'); last=1; print('saved',len(g.inp))
    if p>=1.1 : g.save('b1_10'); break
g.e.close()
