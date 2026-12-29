import sys; sys.path.insert(0,'/tmp/w/bz'); from biz import *; import math,pickle
e=Biz('t1'); M=0x80366BA4; t0=time.time(); SEQ=[('',0,0)]*4+[('',0,-80)]*2+[('',0,0)]*20+[('A',0,0)]*3+[('',0,0)]*20+[('A',0,0)]*3
print('start',time.time()-t0); f0=None; lm=None; still=0; ev=[]
for i in range(3000):
    b,x,y=SEQ[i] if i<len(SEQ) else ('R' if i>150 else '',0,0)
    e.step(b,x,y)
    if i in(60,130,250): e.shot('/srv/bz/w/n%d.png'%i)
    if i<200: continue
    p=e.w(M+8); m=(e.w(p) if p>>24==0x80 else -9)+e.rf(M); u=e.w(0x80040CF4)
    if f0 is None:
        if 0<m<.01 and p>>24==0x80: f0=u-52; print('go at input',i,'u',u); e.save('/srv/bz/w/tun0.State')
        continue
    f=(u-f0)/2
    if lm is not None:
        if m-lm<1e-7: still+=1
        else:
            if still>40: ev.append((f,round(m,4)))
            still=0
        if still==12: ev.append((-f+6,round(m,4)))
    lm=m
    if f>=700: e.save('/srv/bz/w/tun700.State'); break
print(ev,'inputs',e.n,'f',f,'m',m,round(time.time()-t0)); pickle.dump((e.log,f0),open('/tmp/w/bz/pre.p','wb')); e.close()
