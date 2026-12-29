import sys,struct,math; sys.path.insert(0,'/srv/bz')
from biz import Biz
import tr
def objs(e):
    o=e.w(0x8004A9F4); r=[]; k=0
    while o>>24==0x80 and k<60:
        k+=1; ud=e.w(o+0x58)
        if ud>>24==0x80:
            i=e.w(ud); m=e.w(o+0x48); p=None
            if m>>24==0x80:
                u=e.w(m+0x4C)
                if u>>24==0x80: p=tuple(e.rf(u+8+4*j) for j in range(3))
            r.append(dict(o=o,id=i,p=p,yaw=(e.rf(u+0x20) if p else None),t=e.rf(o+0x4C),fl=e.w(o+0x50),rad=e.rf(ud+0x58),tg=e.w(ud+0x10),path=e.rf(ud+0xEC),an=e.w(ud+0x80)))
        o=e.w(o+4)
    return r
def cam(e):
    c=e.w(0x80382C30); return [e.rf(c+0x3C+4*i) for i in range(6)] if c>>24==0x80 else None
def cart(e): return e.rf(0x80366BA4),e.rf(0x80366BA8),e.w(0x80366BAC)
START=[tr.parse(l) for l in tr.L[:215]]
