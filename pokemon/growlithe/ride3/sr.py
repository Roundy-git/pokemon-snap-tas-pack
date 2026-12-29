from ds import *
import random,multiprocessing as mp
AL=C.CDLL('/srv/gw/liban.so'); AL.init(co.c,C.byref(St())); AL.loadct(); AL.loadtb(); AL.loadmk(); AL.geo2.restype=fl; AL.geo.restype=fl
class Act(C.Structure): _fields_=[(k,it) for k in 'c n x y k r w'.split()]
def anneal(w,acts=None,n=3,di=0,secs=5,seed=1,T=100,mode=1,fixn=0,qmax=5.48):
    C.c_int.in_dll(AL,'MODE').value=mode; C.c_float.in_dll(AL,'QMAX').value=qmax
    A=(Act*14)(*[Act(*a) for a in (acts or [])]); na=it(len(acts or [])); d=it(di); bt=it(); ev=it(); AL.anneal.restype=fl
    v=AL.anneal(co.c,C.byref(w),n,A,C.byref(na),C.byref(d),C.c_double(secs),C.c_ulonglong(seed),fl(T),C.byref(bt),fixn,C.byref(ev))
    return v,[tuple(getattr(a,k) for k in 'c n x y k r w'.split()) for a in A[:na.value]],d.value,bt.value,ev.value
def steps(w,acts,di=0,bt=0):
    """inputs step by step from the simulator, and the end state"""
    L=[]; z=cpw(w)
    def s(b,x,y): L.append((b,x,y)); return wstep(z,b,x,y)
    for c,n,x,y,k,r,wt in acts:
        h=0x10 if r&1 else 0; e=r>>1
        for _ in range(wt): s(h,0,0)
        for k_ in ([c]*(e+1) if c else [2,1]*e):
            s(h|k_,0,0)
            for _ in range(16): s(h,0,0)
        g_=0
        while z.c.thr>n and g_<60: g_+=1; s(h,0,0)
        for _ in range(n): s(h,x,y)
        while z.c.thr>0: s(h,x,y)
        s(h|k,x,y); s(h,0,0)
    p=z
    for t in range(bt): p=cpw(z); s(0x10 if t<di else ((1 if (t//17)&1 else 2) if di<0 and t<-di//34*34 and t%17==0 else 0),0,0)
    if bt: VL.photo(C.byref(z),C.byref(p))
    return L,z
def geo(z): o=(fl*3)(); c=AL.geo(C.byref(z),o); return round(c,1),[round(q,2) for q in o]
def P(z): return round(z.c.blk+z.c.m,4)

def geo2(z): v=AL.geo2(C.byref(z)); g=lambda n:C.c_float.in_dll(AL,n).value; return 6600-v,g('AIMY'),g('AIMP'),list((it*3).in_dll(AL,'VIS')),list((it*3).in_dll(AL,'TOT'))
