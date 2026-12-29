from g import *
g=G('r0',170); menu(g.e); g.inp=[tuple(q) for q in g.e.log]; t0=time.time()
g.inp=list(g.e.log); n=0; last=None; hold=0
while time.time()-t0<150:
    c=g.cart(); b='R'
    if g.z is None: b=''
    g.step(b); n+=1
    if g.z is not None:
        c=g.cart(); p=c['blk']+c['m']
        if n%200==0: print(n,round(p,4),round(c['lat'],2),'err',round(g.last,3),flush=True)
        if last is not None and abs(p-last)<1e-7: hold+=1
        else: hold=0
        last=p
        if hold>30: print('stopped at',n,p); break
        if p>5: break
g.save('egg0'); print(len(g.inp)); g.e.close()
