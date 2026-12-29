from gq import *
g=G('rflt',110); g.load('pa')
while g.z is None: g.step()
REC=hook(g); t0=g.z.t; ev=[]; last=None
def go(n,b=''):
    for _ in range(n): 
        g.step(b,0,0); m=sqs(g).get(1); 
        if m: 
            a=MA.get(m['ma'],-1); global last
            if a!=last: ev.append((g.z.t,a)); last=a
import time as T
fl=bn(4) if callable(bn) else 4
go(20); g.step(fl,0,0); g.step('',0,0); print('press1',g.z.t); go(420); print(ev); ev.clear()
g.step(fl,0,0); go(50); g.step(fl,0,0); print('press3',g.z.t); go(420); print(ev,g.z.t, g.z.m)
g.e.close()
