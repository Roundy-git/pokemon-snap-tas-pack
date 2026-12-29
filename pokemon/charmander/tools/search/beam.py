from pn import *
import cr,time,sys,pickle
from thr import vel
from tab import table
import multiprocessing as mp
R1=np.load('rail1.npy'); _,ui=np.unique(R1[:,1],return_index=True); R1=R1[ui]
def eye_p(p): return np.array([np.interp(p,R1[:,1],R1[:,k]) for k in(3,4,5)])
def track(T0,p0,rate=1.):
    """T -> p along the reference ride, from the present cart position"""
    t0=np.interp(p0,R1[:,1],R1[:,0]); return lambda T: float(np.interp(t0+(T-T0)*rate,R1[:,0],R1[:,1]))
FE=[eye_p(p) for p in(4.74,4.77,4.80,4.83)]
def mons(S): return [(c['x'],c['y'],c['z'],c['yaw'],cr.ANM[int(c['st'])],float(c['at'])) for c in S['c'][:S['n']]]
def heur(S):
    M=mons(S); xz=np.array([(m[0],m[2]) for m in M]); far=np.maximum(0,np.hypot(xz[:,0]+7680,xz[:,1]-900)-250)
    M2=[(m[0],m[1],m[2],m[3],8,20.) for m in M]
    return max(pano(E,M2)[0] for E in FE)-1.2*far.sum()
TB={}
def tabs(tr,T0,n=16,dt=20):
    for i in range(n):
        T=T0+i*dt; E=eye_p(tr(T)); cv=eye_p(tr(T+4))-eye_p(tr(T)); cv/=4
        y=math.atan2(-7680-E[0],950-E[2]); t=table(list(E),tuple(cv),(),y+np.arange(-1.1,1.1,.035),np.arange(-.66,.55,.03),tmax=110); TB[i]=(T,E,cv,t[t[:,6]>0])
def expand(j):
    st,T0,seed,n=j; rng=np.random.default_rng(seed); out=[]; s0=np.frombuffer(st[1],cr.SM).copy()
    for _ in range(n):
        s=s0.copy(); S=s[0]; gap=47+int(rng.integers(0,45)) if rng.random()<.6 else 47; Tt=max(st[2]+gap,T0+12); i=int(round((Tt-T0)/20)); 
        if i not in TB: continue
        cr.run(s,Tt-int(S['T'])); T_,E,cv,tb=TB[i]
        # target: near the crowd or the goal
        if rng.random()<.35: c=S['c'][int(rng.integers(0,S['n']))]; g=(c['x'],c['z'])
        else: g=(-7680,880)
        w=np.exp(-((tb[:,3]-g[0])**2+(tb[:,5]-g[1])**2)/2/rng.choice([90,200,350])**2)+1e-9; k=rng.choice(len(tb),p=w/w.sum()); a=tb[k]; yw,pt=a[0]+rng.uniform(-.015,.015),a[1]+rng.uniform(-.015,.015)
        cr.add(s,E,vel(E,yw,pt,cv)); best=(0,)
        cr.run(s,70); h=heur(S)
        if tr_(Tt+45)>4.69:
            f=s.copy()
            f=s0.copy(); cr.run(f,Tt-int(f[0]['T'])); cr.add(f,E,vel(E,yw,pt,cv)); cr.run(f,44); 
            for q in range(30):
                T=int(f[0]['T']); p=tr_(T)
                if p>4.88: break
                if (f[0]['c']['st'][:f[0]['n']]==2).any() and p>4.70:
                    v,o=pano(eye_p(p),mons(f[0]))
                    if v>best[0]: best=(v,T,p,o,mons(f[0]))
                cr.run(f,6)
        # store the state right at the throw, so that the next throw can come 47 later
        g_=s0.copy(); cr.run(g_,Tt-int(g_[0]['T'])); cr.add(g_,E,vel(E,yw,pt,cv))
        out.append((h,g_.tobytes(),Tt,st[3]+[(Tt,yw,pt,a[3],a[5])],best))
    return out
def beam(s,T0,p0,lastT,secs=60,B=36,n=24,rate=1.,seed=0,verbose=1):
    global tr_; tr_=track(T0,p0,rate); TB.clear(); tabs(tr_,T0,n=40)
    L=[(0,s.tobytes(),lastT,[])]; best=[]; t0=time.time(); d=0
    with mp.get_context('fork').Pool(4) as pool:
        while time.time()-t0<secs and L:
            m=max(1,B*n//len(L)); J=[(l,T0,seed*10007+d*1009+i*7+k,max(1,m//4)) for i,l in enumerate(L) for k in range(4 if len(L)<8 else 1)]
            if len(L)>=8: J=[(l,T0,seed*10007+d*1009+i*7,m) for i,l in enumerate(L)]
            O=[o for r in pool.imap_unordered(expand,J,chunksize=1) for o in r]; d+=1
            for o in O:
                if o[4][0]: best.append((o[4][0],o[3],o[4][1:]))
            best.sort(key=lambda b:-b[0]); best=best[:200]; O=[o for o in O if tr_(o[2])<4.80]; O.sort(key=lambda o:-o[0]-0.0); L=[]
            # keep a mix over throw times
            for o in O:
                if len(L)<B and sum(abs(o[2]-l[2])<12 and abs(o[0]-l[0])<1 for l in L)<1: L.append(o)
            if verbose: print('depth',d,'%.0fs'%(time.time()-t0),'heur',[round(o[0]) for o in O[:3]],'T',L[0][2] if L else None,'best photo',[round(b[0]) for b in best[:4]],flush=True)
    return best
