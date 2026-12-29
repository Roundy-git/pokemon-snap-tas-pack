from lib import *; import sv
from ph import yp,ml
def shoot(e,nm,off,TZ,aim,TS,mx=70,png=None,ramp=12):
    y0,p0=aim; e.load(W+nm+'.State'); L=[]; px=py=0
    def st(*a): e.step(*a); L.append(a)
    b0=e.rd(0x800B0598,0x3a0*4)
    while T(e)<TS:
        t=T(e); r='' if off[0]<=t<off[1] else ' R'
        if t<TZ: st(r.strip())
        elif t<TZ+9: st('Z'+r)
        else:
            y,p=yp(cart(e)); ex=-((y0-y+math.pi)%(2*math.pi)-math.pi)/.0003125; ey=(p0-p)/.0001875
            x=max(-mx,min(mx,ex*.5)); v=max(-mx,min(mx,ey*.5)); x=max(px-ramp,min(px+ramp,x)); v=max(py-ramp,min(py+ramp,v)); px,py=x,v
            if abs(ex)<8: x=0
            if abs(ey)<8: v=0
            st('Z'+r,int(x) if abs(x)>=7 else (int(math.copysign(7,ex)) if abs(ex)>=8 else 0),int(v) if abs(v)>=7 else (int(math.copysign(7,ey)) if abs(ey)>=8 else 0))
    st('Z A R'); st('Z R')
    if png: e.shot(png)
    for i in range(6): st('Z')
    b=e.rd(0x800B0598,0x3a0*4); k=[i for i in range(4) if b[i*0x3a0:(i+1)*0x3a0]!=b0[i*0x3a0:(i+1)*0x3a0]]
    return L,(b[k[-1]*0x3a0:(k[-1]+1)*0x3a0] if k else None),k
def dec(P):
    E=np.array(struct.unpack('>3f',P[4:16])); return E
import numpy as np
if __name__=='__main__':
    from S import oracle
