import sys,struct,math,pickle; sys.path[:0]=['/tmp/w/emu','/srv/bz/bfw']
import numpy as np, oracle
from pth import g,P
class Path:
    def __init__(s,ptr,org):
        d=g(ptr,0x18); s.n,=struct.unpack('>h',d[2:4]); s.u4,pts,s.dur,par,spd=struct.unpack('>fIfII',d[4:])
        assert d[0]==2
        s.p=np.array([struct.unpack('>3f',g(pts+12*i,12)) for i in range(s.n+2)])*100.-np.array(org)  # local? checked below
        s.par=struct.unpack('>%df'%s.n,g(par,4*s.n)); s.c=[struct.unpack('>5f',g(spd+20*i,20)) for i in range(s.n-1)]
    def uni(s,q):
        k=0
        if q>=1: return s.n-2,1.
        while s.par[k+1]<q: k+=1
        tgt=(q-s.par[k])*s.dur; c=s.c[k]
        xs=np.linspace(0,1,201); v=np.sqrt(np.maximum(np.polyval(c,xs),0)); I=np.concatenate([[0],np.cumsum((v[1:]+v[:-1])/2*xs[1])]); return k,float(np.interp(tgt,I,xs))
    def at(s,q):
        k,t=s.uni(q); P=s.p[k:k+4]
        # uniform cubic B-spline
        w=np.array([(1-t)**3,3*t**3-6*t*t+4,-3*t**3+3*t*t+3*t+1,t**3])/6
        dw=np.array([-3*(1-t)**2,9*t*t-12*t,-9*t*t+6*t+3,3*t*t])/6
        pos=w@P; v=dw@P; return pos,math.atan2(v[0],v[2])%(2*math.pi)
O4=(0,0,0)
