from conf import *
import struct,math,sys,pickle,numpy as np
d=open(RAM,'rb').read()
W=lambda a:struct.unpack('>I',d[a&0x3fffff:(a&0x3fffff)+4])[0]
F=lambda a:struct.unpack('>f',d[a&0x3fffff:(a&0x3fffff)+4])[0]
hm=W(0x800E6B30); tree=W(hm+4); ctree=W(hm+8)
def ground(x,z,n=None):
    """global coords (block0 frame)"""
    X,Z=x/100,z/100; n=n or tree
    while 1:
        if F(n)*X+F(n+4)*Z+F(n+8)<=0: p,c=W(n+0x18),W(n+0x10)
        else: p,c=W(n+0x14),W(n+0xc)
        if p: break
        if not c: return None
        n=c
    h=-(F(p)*X+F(p+4)*Z+F(p+12))/F(p+8) if F(p+8) else 0
    return h*100,(W(p+16)>>8)&0xffffff
def interp(a):
    n=struct.unpack('>h',d[(a&0x3fffff)+2:(a&0x3fffff)+4])[0]; pt=W(a+8); return d[a&0x3fffff],n,F(a+12),[[round(F(pt+12*i+4*k)*100) for k in range(3)] for i in range(n)]
