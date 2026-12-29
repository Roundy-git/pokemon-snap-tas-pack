from g import *
g=G('r1',300); g.load('egg0'); t0=time.time(); n=0; last=None; st_=0; thr=0
while time.time()-t0<100:
    c=g.cart(); p=c['blk']+c['m']; b='R' if st_==0 else ''
    if last is not None and abs(p-last)<1e-7: st_+=1
    else: st_=0
    last=p
    if p>4.35 and st_==20 and thr==0: g.save('egg1'); print('egg',p,g.e.n)
    if p>4.35 and st_>20 and st_%60==25: b='A'; thr+=1
    g.step(b); n+=1
    if n%250==0: print(n,round(p,4),st_,round(time.time()-t0),flush=True)
    if p>4.9: break
g.save('p49'); print('end',p,len(g.inp),'throws',thr,'err',g.last); g.e.close()
