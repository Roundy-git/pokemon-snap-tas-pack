import sys; A_=sys.argv[:]; sys.argv=['x','1','1','40','/dev/null']
from fin import *; from opt import oracle
import random,os
w,sec=int(A_[1]),float(A_[2]); cfg=eval(A_[3]); r=Thr('l%d'%w,sec+14); t0=time.time(); raw=r.steps; ta=lambda: round(r.abc()['A']['t']/.3)
third(r); [r.step() for _ in range(3)]; r.step('Start'); [r.step() for _ in range(31)]; r.step('Start'); r.step('Start'); f=ta(); n=0
while ta()==f and n<90: r.step(); n+=1
D=raw()-(ta()+35+S0); r.steps=lambda: raw()-D; f3='/srv/bz/w/PT_%d.State'%w; r.save(f3); L0=list(r.log); print(w,'paused',n,'D',D,'step',r.steps()-S0,{k:(round(v['p'][1]),round(v['t'],1)) for k,v in r.abc().items()},flush=True)
def rec(): return r.e.rd(0x800B0598,0x3a0)
out=[]
for c in cfg:
    if time.time()-t0>sec: break
    r.load(f3); r.log=list(L0); go(r,*c)
    while r.steps()-S0<355: r.step('Z')
    p5='/srv/bz/w/Q5_%d.State'%w; r.save(p5)
    for k in range(3,7):
        r.load(p5); r0=rec(); [r.step('Z') for _ in range(k)]; r.step('Z A')
        for i in range(10):
            r.step('Z')
            if rec()!=r0: break
        r.step('Z'); b=rec()
        if b==r0: continue
        t=[round(struct.unpack('>f',b[0x24+24*i:0x28+24*i])[0],1) for i in range(12) if struct.unpack('>I',b[0x20+24*i:0x24+24*i])[0]>>19==12]
        if 96.6 not in t: 
            if k==6: print(w,c,'t',t)
            continue
        a=oracle.prun([b],n=1)[0]; E=struct.unpack('>6f',b[8:32]); print(w,c,'k',k,a['score'],a['clr'][:3],a['tot'][:3],t,'eye %.0f yaw %.3f pit %.3f'%(E[0],math.atan2(E[3]-E[0],E[5]-E[2]),math.asin((E[4]-E[1])/20)),flush=True); out.append((a['score'],c,k,b)); break
out.sort(key=lambda z:-z[0]); pickle.dump(out,open('pu_%d.p'%w,'wb')); r.e.close()
