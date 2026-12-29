# apple 3 thrown at frame k3 with aim offset, the rest as in the TAS (last apple at k4), then photo records
from ph import *; from shm import plan
tag=sys.argv[1]; C=eval(sys.argv[2]); d=D('a3'+tag,'S0',secs=112); d.ev=[]; T=time.time(); W=[]; cur=None
for c in C:
    if time.time()-T>70: print('skip',c); continue
    k3,dy,dp=c[:3]; k4=c[3] if len(c)>3 else 278; pl=c[4] if len(c)>4 else {}
    if cur!=pl:
        P=plan(**pl); d.load('S0'); d.sx=d.sy=0; d.ev=[]
        for b,x,y in P[:216]: d.step(b,x,y)
        d.save('A3'+tag); cur=pl; evb=list(d.ev)
    d.load('A3'+tag); d.sx=d.sy=0; d.ev=list(evb)
    while d.k<k3: d.steer(1.163+dy,-.24+dp,'',mx=75,gain=300)
    d.step('A',0,0); d.step('A',0,0); d.step('R',0,0); d.step('R',0,0)
    while d.k<244: d.step('',0,0)
    Q=plan()
    while d.k<min(k4,278): d.step(*Q[d.k])
    while d.k<k4: d.step('',0,0)
    d.step('A',0,0); d.step('A',0,0); ks=d.k; d.save('A4'+tag); ev0=list(d.ev); R=[]; ev=None
    for kA in (314,316,318):
        d.load('A4'+tag); d.sx=d.sy=0; d.ev=list(ev0)
        while d.k<298: d.steer(.46,-.03,'',mx=75,sl=12,gain=420)
        while d.k<kA: d.step('Z',0,0)
        if ev is None: ev=list(d.ev); s=snap(d)
        d.step('Z A',0,0); d.step('Z A',0,0)
        for i in range(6): d.step('Z',0,0)
        R.append((kA,.46,bytes(d.e.rd(0x800B0598,0x3a0))))
    W.append(({str(c):0},ks,ev,s,R)); pickle.dump(W,open('shm_s%s.p'%tag,'wb'))
d.e.close()
