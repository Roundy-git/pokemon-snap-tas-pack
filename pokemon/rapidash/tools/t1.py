from drv import *
d=D('t1'); thr=0; t0=time.time()
while d.k<330 and time.time()-t0<50:
    if d.k<10: d.step('',0,min(50,10*d.k+10))
    elif d.k<12: d.step('A',0,0)
    elif d.k==12: print('apple',d.contacts(simthrow(d.I[0]['p'],d.I[0]['v']))); d.step('C_Right R')
    elif d.k<15: d.step('C_Right R')
    else: d.step('R')
    if d.k%15==0: print(d.info(),flush=True)
print(d.ev); d.e.shot(W_+'t1.png'); d.e.close()
