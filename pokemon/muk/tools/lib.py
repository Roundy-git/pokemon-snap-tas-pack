from nav import *
SEED=0x80040F40
def pokes(e,ids=(88,89)):
    """list of dicts for Grimer/Muk, by object list"""
    out=[]; o=e.w(0x8004A9F4); n=0
    while o and n<60:
        n+=1; u=e.w(o+0x58); 
        if u>>24==0x80:
            i=e.w(u)
            if i in ids:
                d=e.w(o+0x48); t=e.w(d+0x4c)
                out.append(dict(o=o,u=u,id=i,beh=e.w(u+0x88),x=e.rf(t+8),y=e.rf(t+12),z=e.rf(t+16),yaw=e.rf(t+0x20),at=e.rf(o+0x4c),anim=e.w(u+0x80),fl=e.w(o+0x50)&1,ds=e.w(u+0xac),proc=e.w(u+0x94),ctr=e.w(u+0xb4),nh=e.w(u+0xb0),pf=e.w(u+0x8c),lp=e.w(u+0x14)))
        o=e.w(o+4)
    return out
