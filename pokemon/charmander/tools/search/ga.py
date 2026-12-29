from rs3 import *
def rthrow(rng,t,T0,front):
    ii=int(round((t-T0)/20))
    if ii not in TB: return None
    tb=TB[ii][3]; w=(tb[:,5]<(920 if front else 1500))&(tb[:,3]>-8000)&(tb[:,3]<-7300); c=np.flatnonzero(w)
    if not len(c): return None
    a=tb[rng.choice(c)]; return (int(t),a[0]+rng.uniform(-.015,.015),a[1]+rng.uniform(-.015,.015))
def gaw(j):
    sb,T0,p0,seed,secs,Tm,init,lo,rate=j; rng=np.random.default_rng(seed); tr=track(T0,p0,rate); s0=np.frombuffer(sb,cr.SM).copy(); t0=time.time(); n=0; P=[]
    for A in init: 
        b=simplan(s0,A,tr); 
        if b[0]: P.append((b[0],A,b[1:]))
    def randplan(pre=()):
        A=list(pre); t=A[-1][0]+47 if A else lo; m=int(rng.integers(1,4))
        for i in range(m):
            t=t+int(rng.exponential(35) if rng.random()<.8 else rng.integers(0,200)); 
            if t>Tm: break
            q=rthrow(rng,t,T0,rng.random()<.6)
            if q is None: break
            A.append(q); t+=47
        return A
    MU=30
    while time.time()-t0<secs:
        n+=1; r=rng.random(); fr=(time.time()-t0)/secs
        if len(P)<MU and not init or r<.1*(1-fr): A=randplan()
        else:
            b=P[min(len(P)-1,int(rng.exponential(8*(1-fr)+1.5)))]; A=[tuple(a) for a in b[1]]
            if r<.45-.2*fr: k=int(rng.integers(0,len(A)+1)); A=randplan(A[:k])
            elif r<.92:
                k=len(A)-1-min(len(A)-1,int(rng.exponential(.8))); sc=10**(-2.6*rng.random()); a=A[k]; A[k]=(a[0]+(int(rng.integers(-6,7)) if rng.random()<.25 else 0),a[1]+.15*sc*rng.normal(),a[2]+.15*sc*rng.normal())
            else:
                if len(A)<2: continue
                A.pop(int(rng.integers(0,len(A))))
        if not A or A[0][0]<lo or any(A[i+1][0]-A[i][0]<47 for i in range(len(A)-1)) or any(not -.7<x[2]<.55 for x in A): continue
        v=simplan(s0,A,tr,step=6)
        if v[0]<5000: continue
        # niche: replace a near-identical plan (same last two throws within a bit) only if better
        key=(len(A),round(A[-1][0]/15),round(A[-1][1]/.08),round(A[-1][2]/.08)); same=[i for i,q in enumerate(P) if (len(q[1]),round(q[1][-1][0]/15),round(q[1][-1][1]/.08),round(q[1][-1][2]/.08))==key]
        if len(same)>=3:
            i=max(same,key=lambda i:-P[i][0])
            if v[0]<=P[i][0]: continue
            P.pop(i)
        P.append((v[0],A,v[1:])); P.sort(key=lambda b:-b[0]); P=P[:MU]
    return P,n
def ga(s,T0,p0,secs=60,Tm=6360,seed=0,init=(),lo=None,rate=1.,pool=None):
    TB.clear(); tabs(track(T0,p0,rate),T0,n=max(2,int((Tm-T0)//20+2)))
    with mp.get_context('fork').Pool(4) as pool: R=pool.map(gaw,[(s.tobytes(),T0,p0,seed*100+i,secs,Tm,list(init[i::4]),T0+12 if lo is None else lo,rate) for i in range(4)],chunksize=1)
    return sorted([b for x in R for b in x[0]],key=lambda b:-b[0]),sum(x[1] for x in R)
if __name__=='__main__':
    b,T,p=pickle.load(open('s0.p','rb')); s=np.frombuffer(b,cr.SM).copy(); r,n=ga(s,T,p,secs=float(sys.argv[2]),seed=int(sys.argv[1])); print(n)
    for x in distinct(r,4): print(desc(x))
    pickle.dump(r,open('ga%s.p'%sys.argv[1],'wb')); print([[round(float(q),1) for q in m] for m in r[0][2][3]])
