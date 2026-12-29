import sys,struct,math,time,pickle,zipfile; sys.path.insert(0,'/srv/bz')
from biz import Biz
import tr
M=0x80366BA4
def movie(p): return [tr.parse(l) for l in zipfile.ZipFile(p).read('Input Log.txt').decode('utf-8-sig').splitlines() if l.startswith('|')]
def wrap(a): return (a+math.pi)%(2*math.pi)-math.pi
def objs(e,head=0x8004A9F4):
    o=e.w(head); r=[]; k=0
    while o>>24==0x80 and k<60:
        k+=1; ud=e.w(o+0x58); m=e.w(o+0x48); p=yaw=None
        if m>>24==0x80:
            u=e.w(m+0x4C)
            if u>>24==0x80: p=tuple(e.rf(u+8+4*j) for j in range(3)); yaw=e.rf(u+0x20)
            else: p=tuple(e.rf(m+0x1c+4*j) for j in range(3))
        r.append(dict(o=o,id=e.w(ud) if ud>>24==0x80 else -1,p=p,yaw=yaw,t=e.rf(o+0x4C),fl=e.w(o+0x50)))
        o=e.w(o+4)
    return r
def geos(e): return [q for q in objs(e) if q['id']==74]
def items(e): return [q['p'] for q in objs(e,0x8004A9F8) if q['p']]
def cam(e):
    c=e.w(0x80382C30); return [e.rf(c+0x3C+4*i) for i in range(6)] if c>>24==0x80 else None
def ang(e):
    v=cam(e); d=[v[i+3]-v[i] for i in range(3)]; return math.atan2(d[0],d[2]),math.asin(max(-1,min(1,d[1]/20))),v[:3]
def cart(e):
    b=e.w(M+8); return (e.w(b) if b>>24==0x80 else -1),e.rf(M),e.rf(M+4)
T=lambda e:e.w(0x80040CF4)
