from rl import *
import numpy as np
def items(e):
    O=off(e); o=e.w(0x8004A9F8); r=[]
    while o and len(r)<30:
        d=e.w(o+0x48); u=e.w(o+0x58)
        if u>>24==0x80 and d>>24==0x80: r.append(dict(o=o,id=e.w(u),hdr=e.rd(u,8).hex(),p=[e.rf(d+0x1c+4*i)+O[i] for i in range(3)],v=[e.rf(u+8+4*i) for i in range(3)]))
        o=e.w(o+4)
    return r
def view(e):
    c=cart(e); d=[c['at'][i]-c['eye'][i] for i in range(3)]; n=math.sqrt(sum(x*x for x in d)) or 1
    return c['eye'],math.atan2(d[0],d[2]),math.asin(d[1]/n)
