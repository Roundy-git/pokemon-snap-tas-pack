from pn import *
import cr,time,sys,pickle
from pen import pen
import multiprocessing as mp
AN=cr.X
for f in('ann','evalx'): getattr(AN,f).restype=ct.c_double
for i,k in enumerate(KEY): m=D[k].astype('f4').copy(); keep.append(m); AN.setm(i,m.ctypes.data_as(fp),len(m)); AN.mk(i,m.ctypes.data_as(fp),len(m))
AN.sett(T.ctypes.data_as(fp),len(T),TC.ctypes.data_as(ub)); AN.mk(-1,T.ctypes.data_as(fp),len(T))
_m=np.zeros((10,101),'i2')
for a in(0,3,8,4,9):
    for t in range(101): _m[a,t]=mid(a,min(t,{0:59,3:31,8:100,4:29,9:54}[a]))
AN.setmid(_m.ctypes.data_as(ct.c_void_p)); vp=lambda s:s.ctypes.data_as(ct.c_void_p)
import os
if os.environ.get('WIN'): _w=[float(x) for x in os.environ['WIN'].split(',')]; AN.setwin(*[ct.c_double(x) for x in _w]); AN.setth(ct.c_double(_w[2])); AN.setph(ct.c_double(_w[3]),8); AN.setpmx(ct.c_double(float(os.environ.get("PMX","0"))))
def mons(S): return [(c['x'],c['y'],c['z'],c['yaw'],cr.ANM[int(c['st'])],float(c['at'])) for c in S['c'][:S['n']]]
def eyeS(s): E=np.zeros(3); AN.geteye(vp(s),E.ctypes.data_as(dp)); return E
def arr(P): return np.array([a[:3] for a in P],'f8').reshape(-1,3).copy()
def evalx(s,P):
    if any(a[2]<-.395 for a in P): return 0,0,cr.new()
    A=arr(P); bt=ct.c_int(); v=AN.evalx(vp(s),A.ctypes.data_as(dp),len(A),0,0,0,ct.byref(bt)); b=cr.new(); AN.getbs(vp(b)); return v,bt.value,b
def final(s,P):
    """(score by the accurate panorama, plan, (T,p,aim,mons,eye))"""
    v,T,b=evalx(s,P)
    if v<=0: return 0,P,None
    best=(0,)
    for k in range(3):
        M=mons(b[0]); E=eyeS(b); w,o=pano(E,M); w=w-pen(E,M,b[0]['a'][:b[0]['na']]) if w>0 else w
        if w>best[0] and o[2]>-.39: best=(w,(int(b[0]['T']),float(b[0]['p']),o,M,E))
        cr.run(b,1)
    return (best[0],P,best[1]) if best[0] else (0,P,None)
def ann(s,plan,lo,secs,hot=60,seed=0,y0=None,L0=None):
    AN.sety0(ct.c_double(float(s[0]['yw']) if y0 is None else y0),int(s[0]['T']) if L0 is None else int(L0))
    A=np.zeros((14,3)); A[:len(plan)]=arr(plan); k=ct.c_int(len(plan)); bt=ct.c_int(); lg=np.zeros(2)
    v=AN.ann(vp(s),A.ctypes.data_as(dp),ct.byref(k),int(lo),0,0,0,ct.c_double(secs),ct.c_double(hot),ct.c_uint64(seed+1),ct.byref(bt),ct.c_double(0),lg.ctypes.data_as(dp))
    return v,[(float(a[0]),float(a[1]),float(a[2])) for a in A[:k.value]],int(lg[0]),int(lg[1])
def rnd(rng,lo):
    A=[];t=lo+int(rng.integers(0,40))
    for i in range(int(rng.integers(2,9))): A.append((t,rng.uniform(-1.9,-.1),rng.uniform(-.38,.3))); t+=60+int(rng.integers(0,70))
    return A
def job(j):
    sb,seed,secs,plan,hot,lo=j; s=np.frombuffer(sb,cr.SM).copy(); rng=np.random.default_rng(seed); lo=lo or int(s[0]['T'])+2
    if plan is None: L=[rnd(rng,lo) for _ in range(300)]; plan=max(L,key=lambda q:evalx(s,q)[0])
    plan=[(a[0],a[1],max(-.389,a[2])) for a in plan]
    v,P,n,e=ann(s,plan,lo,secs,hot,seed); return final(s,P)+(v,n,seed)
def multi(s,plans,secs,N,hot=60,seed=0,lo=0,procs=int(os.environ.get("NP","4"))):
    with mp.get_context('fork').Pool(procs) as pool: r=pool.map(job,[(s.tobytes(),seed+i,secs,plans[i%len(plans)] if plans else None,hot,lo) for i in range(N)],chunksize=1)
    return sorted(r,key=lambda b:-b[0])
def desc(b):
    if not b[2]: return '0 '+str(b[1])
    Tp,pp,o,M,E=b[2]; return '%.0f photo T%d p%.3f aim %.2f %.2f main %d clr %s tot %s | %s'%(b[0],Tp,pp,o[1],o[2],o[3],o[4:10].astype(int),o[10:16].astype(int),[(int(a[0]),round(a[1],3),round(a[2],3)) for a in b[1]])
def distinct(r,n=4):
    L=[]
    for b in r:
        if all(abs(b[0]-l[0])>2 or len(b[1])!=len(l[1]) for l in L): L.append(b)
        if len(L)==n: break
    return L
def load(f): b=pickle.load(open(f,'rb')); return np.frombuffer(b[0],cr.SM).copy()
if __name__=='__main__':
    st,seed,out,mins=sys.argv[1],int(sys.argv[2]),sys.argv[3],float(sys.argv[4]); s=load(st); pool_=[]; t0=time.time(); g=0; sd=sys.argv[5:]
    pl=[r[1] for f in sd for r in pickle.load(open(f,'rb'))]
    if pl: pool_=[r for r in (final(s,p) for p in pl) if r[0]]; pool_=[r+(0,0,0) for r in pool_]; pool_.sort(key=lambda b:-b[0]); print('seeds',[round(r[0]) for r in pool_[:8]],flush=True)
    while time.time()-t0<mins*60:
        fresh=(g%3!=2) if not sd else g%4==3; L=distinct(pool_,8 if g%2 else 4)
        R=multi(s,None if fresh or not L else [x[1] for x in L],12 if fresh else 25,8,[150,120][g%2] if fresh else [30,60,90][g%3],seed*1000+g*10); pool_+=[r for r in R if r[0]]; g+=1
        pool_.sort(key=lambda b:-b[0]); pool_=pool_[:60]; pickle.dump(pool_,open(out,'wb')); print('%.0fs'%(time.time()-t0),'fresh' if fresh else 'deep',[round(r[0]) for r in R],'top',[round(x[0]) for x in distinct(pool_,6)],flush=True)
