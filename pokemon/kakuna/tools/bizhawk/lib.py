import sys; sys.path.insert(0,'/tmp/w/bz'); sys.path.insert(0,'/tmp/w/emu')
from biz import Biz
import struct,math,pickle,time,json
M=0x80366BA4
def f32(w): return struct.unpack('>f',struct.pack('>I',w))[0]
def poks(e,ids=(14,101,125)):
    o=e.w(0x8004A9E8+12); r=[]; n=0
    while o>>24==0x80 and n<40:
        n+=1; ud=e.w(o+0x58); do=e.w(o+0x48)
        if ud>>24==0x80 and do>>24==0x80 and e.w(ud) in ids:
            s=e.w(do+0x4c); P=None
            if s>>24==0x80:
                k=e.rd(s,3); c=s+4
                for t in k:
                    if t==1: P=[e.rf(c+4+4*i) for i in range(3)]; c+=0x10
                    elif t==2: c+=0x14
                    elif t==3: c+=0x10
            if P is None: P=[e.rf(do+0x1c+4*i) for i in range(3)]
            r.append((e.w(ud),P,e.w(ud+128),e.rf(o+0x4c),e.w(o+0x50)))
        o=e.w(o+4)
    return r
def st(e):
    c=e.w(0x80382C30); b=e.w(M+8); v=[e.rf(c+0x3c+4*i) for i in range(6)] if c>>24==0x80 else [0]*6
    d=[v[3+i]-v[i] for i in range(3)]
    return dict(n=e.n,df=e.w(0x80040CF8),ls=e.w(0x80040CF4),k=e.w(b) if b>>24==0x80 else -1,p=e.rf(M),c=e.rf(M+4),eye=v[:3],yaw=math.atan2(d[0],d[2]),pit=math.asin(max(-1,min(1,d[1]/20))),seed=e.w(0x80040F40))
