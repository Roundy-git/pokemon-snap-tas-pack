from ds import *
import glob,random,sys;sys.path.append('/srv/bu')
import multiprocessing as mp
AL=C.CDLL('/srv/rv/'+os.environ.get('ANL','liban.so')+''); AL.init(co.c,C.byref(St())); setct(AL); AL.geo.restype=fl
_a=sys.argv; sys.argv=['x']
import pa as PA
sys.argv=_a; PA.PL.sp_build(); AL.setpe.argtypes=[C.c_void_p]; AL.setpe(C.cast(PA.PL.pe_eval,C.c_void_p)); AL.useex(int(os.environ.get('EXQ','0'))); AL.setsp.argtypes=[C.c_void_p]; AL.setsp(C.cast(PA.PL.sp_score,C.c_void_p))
class Act(C.Structure): _fields_=[(k,it) for k in 'c n x y k r w'.split()]
def anneal(w,acts=None,n=3,di=0,secs=5,seed=1,T=100,mode=1,fixn=0,qmax=1.62):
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
    for t in range(bt): s(0x10 if t<di else ((1 if (t//17)&1 else 2) if di<0 and t<-di//34*34 and t%17==0 else 0),0,0)
    return L,z
def geo(z): o=(fl*3)(); c=AL.geo(C.byref(z),o); return round(c,1),[round(q,2) for q in o]
def P(z): return round(z.c.blk+z.c.m,4)
