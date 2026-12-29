import sys; A_=sys.argv[:]; sys.argv=['x','1','1','40','/dev/null']
from fin import *
w=int(A_[1]); r=Thr('l%d'%w,112); raw=r.steps; ta=lambda: round(r.abc()['A']['t']/.3); t0=time.time(); third(r); [r.step() for _ in range(3)]; p='/srv/bz/w/tt%d.State'%w; r.save(p); L0=list(r.log)
def rec(): return r.e.rd(0x800B0598,0x3a0)
for gap in eval(A_[2]):
    if time.time()-t0>95: break
    r.steps=raw; r.load(p); r.log=list(L0); f0=r.e.w(0x80040CF4); r.step('Start'); [r.step() for _ in range(gap)]; r.step('Start'); r.step('Start'); f=ta(); n=0
    while ta()==f and n<60: r.step(); n+=1
    D=raw()-(ta()+35+S0); r.steps=lambda: raw()-D; go(r,28,-83,640,24,338)
    while r.steps()-S0<355: r.step('Z')
    p5='/srv/bz/w/Q5_%d.State'%w; r.save(p5); o=[]
    for k in range(0,6):
        r.load(p5); r0=rec(); [r.step('Z') for _ in range(k)]; r.step('Z A')
        for i in range(10):
            r.step('Z')
            if rec()!=r0: break
        r.step('Z'); b=rec(); t=[round(struct.unpack('>f',b[0x24+24*i:0x28+24*i])[0],1) for i in range(12) if struct.unpack('>I',b[0x20+24*i:0x24+24*i])[0]>>19==12]; o.append(t[0] if t else None)
    print(w,'gap',gap,'n',n,'D',D,'photo times',o,flush=True)
r.e.close()
