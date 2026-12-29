import sys,math,struct,time,pickle,os
sys.path.insert(0,'/tmp/w')
from biz import Biz
PH=0x800B0598
def pos(e,do):
    s=e.w(do+0x4c)
    if s>>24==0x80:
        k=e.rd(s,3); c=s+4; P=None;Y=None
        for t in k:
            if t==1: P=[e.rf(c+4+4*i) for i in range(3)]; c+=0x10
            elif t==2: Y=e.rf(c+12); c+=0x14
            elif t==3: c+=0x10
        return P,Y
    return [e.rf(do+0x1c+4*i) for i in range(3)],e.rf(do+0x30)
def pokes(e,ids=None):
    o=e.w(0x8004A9E8+12); r=[]
    while o>>24==0x80 and len(r)<40:
        ud=e.w(o+0x58); do=e.w(o+0x48)
        if ud>>24==0x80 and do>>24==0x80:
            i=e.w(ud)
            if ids is None or i in ids:
                P,Y=pos(e,do); r.append(dict(obj=o,id=i,P=P,Y=Y,t=e.rf(o+0x4c),flags=e.w(o+0x50),beh=e.w(ud+0x88),anim=e.w(ud+0x80),pf=e.w(ud+0x8c),path=e.rf(ud+0xec),hdr=e.w(ud+0xf4),dist=e.rf(ud+0x6c),sp=e.w(ud+0x10c)&0xffff))
        o=e.w(o+4)
    return r
def cam(e):
    c=e.w(0x80382C30); return [e.rf(c+0x3c+4*i) for i in range(3)],[e.rf(c+0x48+4*i) for i in range(3)]
def view(e):
    E,Q=cam(e); d=[Q[i]-E[i] for i in range(3)]; n=math.sqrt(sum(x*x for x in d)) or 1
    return math.atan2(d[0],d[2]),math.asin(d[1]/n)
def prog(e):
    mb=e.w(0x80366BA4); return (e.w(mb) if mb>>24==0x80 else None),e.rf(0x80366BA4+4),e.rf(0x80366BA4+8)
def tick(e): return e.w(0x80040CF4)
def start(e,n=300):
    "from menu savestate into Beach"
    for i in range(6): e.step()
