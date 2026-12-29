from mem import *
import numpy as np
R=Ram(open('/tmp/w/ram_riv.bin','rb').read())
tree=R.u(R.u(0x800E6B30)+4)
# load patches and nodes
def ground(x,z):
    X,Z=x/100,z/100; n=tree
    while 1:
        q=R.f(n,3); c=R.u(n+12,4)
        if q[0]*X+q[1]*Z+q[2]<=0: p,k=c[3],c[1]
        else: p,k=c[2],c[0]
        if p: break
        if not k: return None
        n=k
    a=R.f(p,4); return (-(a[0]*X+a[1]*Z+a[3])/a[2]*100 if a[2] else 0,(R.u(p+16)>>8)&0xffffff)
def groundn(x,z):
    X,Z=x/100,z/100; n=tree
    while 1:
        q=R.f(n,3); c=R.u(n+12,4)
        if q[0]*X+q[1]*Z+q[2]<=0: p,k=c[3],c[1]
        else: p,k=c[2],c[0]
        if p: break
        if not k: return None
        n=k
    a=R.f(p,4); return (-(a[0]*X+a[1]*Z+a[3])/a[2]*100 if a[2] else 0,(R.u(p+16)>>8)&0xffffff,(a[0],a[2],a[1]))
