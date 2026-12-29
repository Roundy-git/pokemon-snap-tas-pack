import sys; A_=sys.argv[:]; sys.argv=['x','1','1','40','/dev/null']
from fin import *; from opt import oracle
import random
w,sec=int(A_[1]),float(A_[2]); cfg=eval(A_[3]); r=Thr('l%d'%w,sec+15); t0=time.time(); out=[]; import os
f3='/srv/bz/w/T3_%d.State'%w; third(r); r.save(f3)
def rec(): return r.e.rd(0x800B0598,0x3a0)
for nR,px,ys,n,zs in cfg:
    if time.time()-t0>sec: break
    r.load(f3); r.log=pickle.load(open(f3+'.log','rb')); go(r,nR,px,ys,n,zs)
    while r.steps()-S0<353: r.step('Z')
    p5='/srv/bz/w/P5_%d.State'%w; r.save(p5); B=[]
    for k in range(9):
        r.load(p5); r0=rec()
        for i in range(k): r.step('Z')
        v=r.view(); st=r.steps()-S0; r.step('Z A')
        for i in range(10):
            r.step('Z'); 
            if rec()!=r0: break
        for i in range(2): r.step('Z')
        b=rec()
        if b==r0: print(w,'no photo k',k); continue
        B.append((k,st,v,b))
    x=oracle.prun([b[3] for b in B],n=1)
    for (k,st,v,b),a in zip(B,x):
        ts=[struct.unpack('>f',b[0x24+24*i:0x28+24*i])[0] for i in range(12) if struct.unpack('>I',b[0x20+24*i:0x24+24*i])[0]>>19==12]
        E=struct.unpack('>6f',b[8:32]); yaw=math.atan2(E[3]-E[0],E[5]-E[2]); pit=math.asin((E[4]-E[1])/20)
        print(w,(nR,px,ys,n,zs),'k',k,'step',st,a['score'],a['clr'][:3],a['tot'][:3],'t',[round(t,1) for t in ts],'eye %.0f %.0f yaw %.3f pit %.3f'%(E[0],E[1],yaw,pit),flush=True); out.append((a['score'],(nR,px,ys,n,zs),k,b))
pickle.dump(out,open('sh_%d.p'%w,'wb')); r.e.close()
