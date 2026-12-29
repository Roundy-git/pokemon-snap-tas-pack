import sys,math,pickle,time; sys.path.insert(0,'/srv/bz/py')
from biz import Biz
def menu(e,c=2):
    for _ in range(6): e.step()
    for _ in range(c):
        for _ in range(4): e.step('',0,-100)
        for _ in range(16): e.step()
    while e.n<110: e.step()
    e.step('A')
    while e.n<118: e.step()
    e.step('A')
def off(e):
    b=e.w(0x80366BAC)
    if not b: return None
    d=e.w(b+4); return [100*e.rf(d+4+4*i) for i in range(3)]
def pokes(e,ids=(78,)):
    O=off(e); out=[]; o=e.w(0x8004A9F4); n=0
    while o and n<60 and O:
        n+=1; u=e.w(o+0x58)
        if u>>24==0x80:
            i=e.w(u)
            if ids is None or i in ids:
                d=e.w(o+0x48); t=e.w(d+0x4c)
                if t>>24==0x80: out.append(dict(o=o,u=u,id=i,beh=e.w(u+0x88),x=e.rf(t+8)+O[0],y=e.rf(t+12)+O[1],z=e.rf(t+16)+O[2],yaw=e.rf(t+0x20),at=e.rf(o+0x4c),anim=e.w(u+0x80),fl=e.w(o+0x50),pf=e.w(u+0x8c),st=e.w(u+0x94),pp=e.rf(u+0x6c)))
        o=e.w(o+4)
    return out
def cart(e):
    c=e.w(0x80382C30); O=off(e); E=[e.rf(c+0x3c+4*i) for i in range(6)]
    return dict(T=e.w(0x80040CF4),blk=e.w(e.w(0x80366BAC)) if e.w(0x80366BAC) else -1,p=e.rf(0x80366BA4),lat=e.rf(0x80366BA8),eye=[E[i]+O[i] for i in range(3)],at=[E[3+i]+O[i] for i in range(3)])
def items(e):
    O=off(e); out=[]; o=e.w(0x8004A9F8); n=0
    while o and n<12 and O:
        n+=1; u=e.w(o+0x58)
        if u>>24==0x80:
            d=e.w(o+0x48); a=e.w(u); out.append(dict(o=o,id=a>>24,st=(a>>16)&255,rest=e.rf(u+4),v=[e.rf(u+8+4*i) for i in range(3)],p=[e.rf(d+0x1c+4*i)+O[i] for i in range(3)]))
        o=e.w(o+4)
    return out
import ctypes as ct
IT=ct.CDLL('/tmp/r/it.so'); _ram=open('/tmp/r/ram.bin','rb').read(); _rb=ct.create_string_buffer(_ram,len(_ram)); IT.init(_rb); _dp=ct.POINTER(ct.c_double)
def simthrow(p,v,apple=1,n=400):
    import numpy as np
    o=np.zeros((n,4)); a=np.array(p,'f8'); b=np.array(v,'f8'); k=IT.sim(a.ctypes.data_as(_dp),b.ctypes.data_as(_dp),apple,n,o.ctypes.data_as(_dp)); return o[:k]
def ground(x,z):
    import numpy as np
    o=np.zeros(4); t=IT.gg(ct.c_double(x),ct.c_double(z),o.ctypes.data_as(_dp)); return o[0],hex(t)
