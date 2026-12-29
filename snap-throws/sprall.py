from conf import *
import ctypes as C,struct,sys,math
L=C.CDLL(so('path')); L.uni.restype=C.c_float; L.uni.argtypes=[C.c_uint32,C.c_float,C.c_int]; L.evalp.argtypes=[C.c_uint32,C.c_float,C.c_int,C.POINTER(C.c_float)]
L.interr=C.c_int.in_dll(L,'ERR')
def f32(x): return struct.unpack('f',struct.pack('f',x))[0]
def spd(x,c): return math.sqrt(max(0,c[0]*x**4+c[1]*x**3+c[2]*x*x+c[3]*x+c[4]))
def integ(s,e,c):
    st=(e-s)/8; return (spd(s,c)+sum((4 if i%2==0 else 2)*spd(s+st*(i-1),c) for i in range(2,9))+spd(e,c))*st/3
import numpy as np
b=open(RAM,'rb').read(); buf=C.create_string_buffer(b,len(b)); L.setram(buf); ERR=C.c_int.in_dll(L,'ERR')
W=lambda a:struct.unpack('>I',b[a&0x3fffff:(a&0x3fffff)+4])[0]; F=lambda a:struct.unpack('>f',b[a&0x3fffff:(a&0x3fffff)+4])[0]
def blocks():
    p=W(0x80366BA4+8); r={}
    while W(p+8)>>24==0x80: p=W(p+8)
    while p>>24==0x80: r[W(p)]=p; p=W(p+0xc)
    return r
B=blocks()
def pmap(q):
    # path-parameter keys of a control line: list of (time, value)
    t=0;K=[];cur=0.0
    while 1:
        w=W(q);cmd=w>>25;mask=(w>>15)&0x3ff;d=w&0x7fff;q+=4
        if cmd==0: break
        if cmd in(1,14): break
        if cmd==13: q+=4; continue
        if cmd==2 or cmd==15: t+=d; continue
        per=2 if cmd in(5,6) else 1
        for i in range(10):
            if mask>>i&1:
                if i==3: K.append((t+d,F(q),cmd))
                q+=4*per
        if cmd in(3,5,8,10): t+=d
    return K
def ev(D,p,fix):
    o=(C.c_float*3)(); L.evalp(D,f32(p),fix,o); return list(o)
def spots(bk,j,lvm=5):
    p=B[bk]; g=W(W(p+4)); ma=W(g+0x18); q=W(ma+4*j); D=W(q+4); w0=[F(W(p+4)+4+4*i)*100 for i in range(3)]; K=pmap(q)
    ts=[k[0] for k in K]; vs=[k[1] for k in K]
    n=W(D)&0xffff; pp=W(D+0x10); sf=W(D+0x14); dur=F(D+0xc); res=[]
    for s in range(n-1):
        c=[F(sf+20*s+4*i) for i in range(5)]; tot=integ(0,1,c)
        def rec(lo,hi,base,lv):
            m=(lo+hi)/2; i1=integ(lo,m,c); i2=integ(m,hi,c)
            if i2>i1*(1+1e-7): res.append(((base+2*i1)/dur+F(pp+4*s),lv))
            if lv<lvm: rec(lo,m,base,lv+1); rec(m,hi,base+i1,lv+1)
        rec(0,1,0,1)
    out=[]
    for p0,lv in res:
        g=[]
        for k in range(-1500,1500):
            pz=f32(p0+k*6e-8)
            if pz>=1: break
            L.uni(D,pz,0)
            if ERR.value==lv: g.append(pz)
        if not g: continue
        X=ev(D,g[len(g)//2],0); T=[(q+r)/2 for q,r in zip(ev(D,g[0]-2e-5,1),ev(D,min(1,g[-1]+2e-5),1))]
        J=[X[i]-T[i] for i in range(3)]; out.append(dict(b=bk,j=j,m=float(np.interp(p0,vs,ts))/100,par=(g[0],g[-1]),lv=lv,n=len(g),J=J,at=[T[i]+w0[i] for i in range(3)],w0=w0))
    return sorted(out,key=lambda r:r['m']),D,K
if __name__=='__main__':
    for bk in (1,2,3):
        for j in (1,2):
            R,D,K=spots(bk,j); print('block',bk,'line',j,'keys',[(k[0],round(k[1],4),k[2]) for k in K])
            for r in R:
                n=math.hypot(r['J'][0],r['J'][2])
                if n>12: print('  m %.4f lv%d n%d jump %4.0f [%5.0f %5.0f] at [%d %d]'%(bk+r['m'],r['lv'],r['n'],n,r['J'][0],r['J'][2],r['at'][0],r['at'][2]))
