import sys,struct,math,pickle,time; sys.path[:0]=['/srv/bz']
from biz import *
M=0x80366BA4; BLK=0
def pos(e,do):
    s=e.w(do+0x4c)
    if s:
        k=e.rd(s,3); c=s+4; P=None;Y=None
        for t in k:
            if t==1: P=[e.rf(c+4+4*i) for i in range(3)]; c+=0x10
            elif t==2: Y=e.rf(c+4+4); c+=0x14
            elif t==3: c+=0x10
        return P,Y
    return [e.rf(do+0x1c+4*i) for i in range(3)],e.rf(do+0x30)
def link(e,l):
    o=e.w(0x8004A9E8+4*l); n=0
    while o>>24==0x80 and n<60: yield o; o=e.w(o+4); n+=1
def pokes(e,ids=None):
    r=[]
    for o in link(e,3):
        ud=e.w(o+0x58); do=e.w(o+0x48)
        if ud>>24==0x80 and do>>24==0x80:
            i=e.w(ud)
            if ids and i not in ids: continue
            P,Y=pos(e,do); r.append(dict(obj=o,id=i,P=P,Y=Y,t=e.rf(o+0x4c),flags=e.w(o+0x50),ud=[e.w(ud+4*k) for k in range(68)]))
    return r
def items(e):
    r=[]
    for o in link(e,4):
        do=e.w(o+0x48)
        if do>>24==0x80: r.append((o,pos(e,do)[0]))
    return r
def st(e):
    b=e.w(M+8); c=e.w(0x80382C30); k=e.w(b) if b>>24==0x80 else -1; d=e.w(b+4) if k>=0 else 0
    E=[e.rf(c+0x3c+4*i) for i in range(3)]; A=[e.rf(c+0x48+4*i) for i in range(3)]; q=[A[i]-E[i] for i in range(3)]
    return dict(T=e.w(0x80040CF4),k=k,p=e.rf(M),lat=e.rf(M+4),E=E,yaw=math.atan2(q[0],q[2]),pit=math.asin(max(-1,min(1,q[1]/20))),W=[e.rf(d+4+4*i)*100 for i in range(3)] if d else None)
def adv(e,n,b='',x=0,y=0):
    for _ in range(n): e.step(b,x,y)
