from lib import *
S='/srv/bz/w/mag/'
def raw(e):
    """magnemites: behaviour -> dict of addresses"""
    o=e.w(0x8004A9E8+12); r={}
    while o>>24==0x80:
        ud=e.w(o+0x58); do=e.w(o+0x48)
        if ud>>24==0x80 and do>>24==0x80 and e.w(ud)==81:
            s=e.w(do+0x4c); k=e.rd(s,3); c=s+4; pos=rot=None
            for t in k:
                if t==1: pos=c+4; c+=0x10
                elif t==2: rot=c; c+=0x14
                elif t==3: c+=0x10
            r[len(r)+1]=dict(o=o,ud=ud,do=do,pos=pos,rot=rot,k=k)
        o=e.w(o+4)
    return r
def wf(e,a,v): e.ev('memory.write_u32_be(%d,%d)'%(a&0x7fffff,struct.unpack('>I',struct.pack('>f',v))[0])); e.c={}
def ww(e,a,v): e.ev('memory.write_u32_be(%d,%d)'%(a&0x7fffff,v)); e.c={}
def setpos(e,m,x,y,z):
    for i,v in enumerate((x,y,z)):
        if v is not None: wf(e,m['pos']+4*i,v)
def getpos(e,m): return [e.rf(m['pos']+4*i) for i in range(3)]
_l=Biz.load
def _load(s,p): assert os.path.exists(p),p; _l(s,p)
Biz.load=_load
import os
def items(e):
    o=e.w(0x8004A9E8+4*LI); r=[]
    while o>>24==0x80 and len(r)<12:
        do=e.w(o+0x48); ud=e.w(o+0x58)
        if ud>>24==0x80 and do>>24==0x80: r.append(dict(o=o,ud=ud,do=do,pos=[round(e.rf(do+0x1c+4*i),2) for i in range(3)],w=[e.w(ud+4*i) for i in range(12)]))
        o=e.w(o+4)
    return r
LI=4
AN={0x8015ebd0:'move',0x8015ee30:'idle',0x8015e8c0:'pulse',0x8015e6a0:'run',0x8015f3b0:'hit',0x8015f900:'react'}
def row(e,m): return [round(q) for q in getpos(e,m)],round(e.rf(m['rot']+12)%6.2832,2),AN.get(e.w(m['ud']+128),'?'),round(e.rf(m['o']+0x4c),1),round(e.rf(m['ud']+27*4))
