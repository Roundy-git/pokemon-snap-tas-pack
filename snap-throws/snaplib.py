from plan1 import *            # spots, flight, aim
import ctypes as C
from lib import st,items,pokes,M,adv
from t1 import cur,wrap
import pickle,random,os
class S(C.Structure): _fields_=[('rx',C.c_int)]+[(k,C.c_float) for k in 'sx yaw cd tsm m spd mul s8 cp at'.split()]+[('t',C.c_float*2),('ini',C.c_float*2),('rate',C.c_float*2),('dur',C.c_float),('D',C.c_uint32*2),('sc',C.c_float*2),('sn',C.c_float*2)]
Z=C.CDLL(so('snapsim')); Z.setram(buf); Z.srch.argtypes=[C.POINTER(S),C.c_int,C.c_long,C.c_int,C.c_int]+[C.c_double]*4+[C.c_int,C.c_int,C.POINTER(C.c_int),C.POINTER(C.c_double),C.c_int]
Z.runs.argtypes=[C.POINTER(S),C.POINTER(C.c_int),C.c_int,C.POINTER(C.c_double)]
def getS(e):
    q=S(); si=lambda a:(lambda v:v-(1<<32) if v>>31 else v)(e.w(a)); q.rx=si(0x80382c14)
    for k,a in dict(sx=0x80382cc0,yaw=0x80382cc8,cd=0x80382cd0,tsm=0x80382c44,m=M,spd=M+0x24,mul=M+0x28,s8=0x803AE47C,cp=M+4).items(): setattr(q,k,e.rf(a))
    b=e.w(M+8); uv=e.w(b+0x14); cp=e.w(b+0x18); q.at=e.rf(uv+0x4c); q.dur=100.
    for j in(0,1):
        d=e.w(cp+4*(j+1)); a=e.w(d+0x6c)
        while a>>24==0x80:
            if e.rd(a+4,1)[0]==4: q.t[j]=e.rf(a+0xc); q.ini[j]=e.rf(a+0x10); q.rate[j]=e.rf(a+0x18); q.D[j]=e.w(a+0x20); break
            a=e.w(a)
    nb=e.w(b+0xc); ncp=e.w(nb+0x18) if nb>>24==0x80 else 0
    for j in(0,1):
        q.sc[j]=e.rf(e.w(cp+4*(j+1))+0x40); q.sn[j]=e.rf(e.w(ncp+4*(j+1))+0x40) if ncp>>24==0x80 else q.sc[j]
    return q
def run(q,xs):
    o=(C.c_double*(8*len(xs)))(); Z.runs(C.byref(q),(C.c_int*len(xs))(*xs),len(xs),o); return [list(o[8*i:8*i+8]) for i in range(len(xs))]
def search(q,j,lv,m,yt,ytol=.02,iters=3000000,seed=1,minA=5,maxout=400,side=1):
    out=(C.c_int*(201*maxout))(); oy=(C.c_double*maxout)(); n=Z.srch(C.byref(q),seed,iters,j-1,lv,m,3e-6,yt,ytol,minA,maxout,out,oy,side)
    return [(oy[i],out[i*201],list(out[i*201+1:i*201+1+out[i*201]+1])) for i in range(n)]
KRX=.0050
Z.srch2.argtypes=[C.POINTER(S),C.c_int,C.c_long,C.c_int,C.c_int]+[C.c_double]*5+[C.c_int,C.POINTER(C.c_int),C.POINTER(C.c_double)]
def search2(q,j,lv,m,gt,gtol=.006,iters=300000,seed=1,maxout=60):
    out=(C.c_int*(261*maxout))(); oy=(C.c_double*maxout)(); n=Z.srch2(C.byref(q),seed,iters,j-1,lv,m,3e-6,gt,gtol,KRX,maxout,out,oy)
    return [(oy[i],out[i*261],list(out[i*261+1:i*261+1+out[i*261]+1])) for i in range(n)]
G3=lambda q:q.yaw+math.atan(.00439*q.rx)
Z.srch3.argtypes=[C.POINTER(S),C.c_int,C.c_long,C.c_int,C.c_int]+[C.c_double]*4+[C.c_int,C.POINTER(C.c_int),C.POINTER(C.c_double)]
def search3(q,j,lv,m,gt,gtol=.008,iters=200000,seed=1,maxout=60):
    out=(C.c_int*(261*maxout))(); oy=(C.c_double*maxout)(); n=Z.srch3(C.byref(q),seed,iters,j-1,lv,m,3e-6,gt,gtol,maxout,out,oy)
    return [(oy[i],out[i*261],list(out[i*261+1:i*261+1+out[i*261]+1])) for i in range(n)]
def aim(E,PV,T):
    """robust: for each pitch find the yaw that points the landing at T, then the pitch with the right distance"""
    az=math.atan2(T[0]-E[0],T[1]-E[2]); D=math.hypot(T[0]-E[0],T[1]-E[2])
    def fl(p,y): return land(E,[50*math.cos(p)*math.sin(y)+PV[0],50*math.sin(p)+PV[1],50*math.cos(p)*math.cos(y)+PV[2]])
    def at(p,y0=None):
        c=50*math.cos(p); u=(math.sin(az),math.cos(az)); perp=PV[0]*u[1]-PV[2]*u[0]   # sideways part to cancel
        if abs(perp)>=c: return None
        y=az-math.asin(perp/c); a=fl(p,y)
        return None if a is None else (y,(a[0]-E[0])*u[0]+(a[2-1]-E[2])*u[1]-D,a[2])
    out=[]; pr=None
    for p in np.arange(-.3,1.15,.02):
        q=at(p)
        if q and pr and pr[1][1]*q[1]<0:
            lo,hi=pr[0],p; fl_=pr[1][1]
            for _ in range(12):
                m=(lo+hi)/2; z=at(m)
                if z is None: break
                if z[1]*fl_>0: lo=m
                else: hi=m
            z=at((lo+hi)/2)
            if z and abs(z[1])<60: out.append(((lo+hi)/2,z[0],z[2]))
        pr=(p,q) if q else None
    return out[:1]
