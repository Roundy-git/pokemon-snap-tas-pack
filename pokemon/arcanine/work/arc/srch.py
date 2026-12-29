import sys; sys.path[:0]=['/srv/ga','/srv/arc']
from ds import *
import random,multiprocessing as mp,glob
AL=C.CDLL('/srv/ga/liban.so'); AL.init(co.c,C.byref(St())); AL.loadct(); AL.loadmk(); AL.geo2.restype=fl; AL.anneal2.restype=fl; C.c_float.in_dll(AL,'QMAX').value=5.62
class Act(C.Structure): _fields_=[(k,it) for k in 'c n x y k r w'.split()]
def ann2(w,acts,secs,seed,T,fx=0,maxn=12):
    A=(Act*18)(*[Act(*a) for a in acts]); na=it(len(acts)); bt=it(); ev=it()
    v=AL.anneal2(co.c,C.byref(w),A,C.byref(na),C.c_double(secs),C.c_ulonglong(seed),fl(T),C.byref(bt),fx,C.byref(ev),maxn)
    return v,[tuple(getattr(a,k) for k in 'c n x y k r w'.split()) for a in A[:na.value]],bt.value,ev.value
def steps(w,acts,bt=0):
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
        g_=0
        while z.c.thr>0 and g_<60: g_+=1; s(h,x,y)
        s(h|k,x,y); s(h,0,0)
    p=z
    for t in range(bt): p=cpw(z); s(0,0,0)
    if bt: VL.photo(C.byref(z),C.byref(p))
    return L,z
def geo2(z): v=AL.geo2(C.byref(z)); g=lambda n:C.c_float.in_dll(AL,n).value; return 6600-v,g('AIMY'),g('AIMP'),list((it*3).in_dll(AL,'VIS')),list((it*3).in_dll(AL,'TOT'))
def rinit(rg,n,fl_=True):
    a=lambda k:(rg.choice([0,0,0,1,2]),rg.randint(14,40),rg.randint(-70,70),rg.randint(-70,70),k,0,rg.choice([0,0,rg.randint(0,60)]))
    A=[a(0x8000) for _ in range(n)]
    if fl_: A.append((0,8,0,0,4,0,rg.randint(0,40)))
    b=a(0x4000); A.append((*b[:6],rg.randint(0,300)) if fl_ else b); A.append((*a(0x8000)[:6],0)); return A
def ld(n): w=wb(open('/srv/ga/st/w_%s.wb'%n,'rb').read()); w.nrand=0; return w
def one(a):
    n,sd,secs,na=a; rg=random.Random(sd); w=ld(n); t0=time.time(); o=[]
    # short tries, then the best longer
    P=[]
    for _ in range(8): P.append(ann2(w,rinit(rg,na,rg.random()<.8),secs*.045,rg.randrange(1<<30),500))
    P.sort(key=lambda r:-r[0]); P=[ann2(w,p[1],secs*.08,rg.randrange(1<<30),200) for p in P[:3]]; P.sort(key=lambda r:-r[0])
    r=ann2(w,P[0][1],secs*.35,rg.randrange(1<<30),90); return n,na,r
if __name__=='__main__':
    secs=float(sys.argv[1]); sd=int(sys.argv[2]); J=[tuple(j.split(':')) for j in sys.argv[3].split(',')]; J=[(n,sd*1000+i,secs,int(k)) for i,(n,k) in enumerate(J)]; os.makedirs('pool',exist_ok=True)
    with mp.Pool(4) as p:
        for i,(n,na,r) in enumerate(p.imap_unordered(one,J)):
            L,z=steps(ld(n),r[1],r[2]); g=geo2(z); print(n,na,round(r[0]),r[3],'t%d m%.3f'%(r[2],z.c.m),[(SN[v.st],round(v.at),round(math.hypot(v.x-z.c.eye[0],v.z-z.c.eye[2]))) for v in z.v],g[3],g[4],'acts',len(r[1]),'F' if any(a[4]==4 for a in r[1]) else '-','steps',len(L),flush=True)
            pickle.dump((r[0],r[1],r[2]),open('pool/%05d_%s_%d.p'%(9999-max(0,r[0]),n,sd*1000+i),'wb'))
