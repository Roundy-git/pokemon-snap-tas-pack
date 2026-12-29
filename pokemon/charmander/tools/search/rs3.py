from refine import *
def rnd(j):
    sb,T0,p0,seed,secs,Tm=j; rng=np.random.default_rng(seed); tr=track(T0,p0); s0=np.frombuffer(sb,cr.SM).copy(); out=[]; t0=time.time(); n=0
    while time.time()-t0<secs:
        n+=1; k=int(rng.integers(1,5)); ts=np.sort(rng.integers(T0+12,Tm,k)); 
        if k>1 and np.diff(ts).min()<47: continue
        A=[]
        for i,t in enumerate(ts):
            ii=int(round((t-T0)/20)); 
            if ii not in TB: break
            tb=TB[ii][3]; w=(tb[:,5]<(900 if i==k-1 and rng.random()<.7 else 1700))&(tb[:,3]>-8200)&(tb[:,3]<-7100)
            c=np.flatnonzero(w)
            if not len(c): break
            a=tb[rng.choice(c)]; A.append((int(t),a[0]+rng.uniform(-.015,.015),a[1]+rng.uniform(-.015,.015)))
        if len(A)<k: continue
        b=simplan(s0,A,tr,step=8)
        if b[0]>5800: out.append((b[0],A,b[1:]))
    out.sort(key=lambda b:-b[0]); return out[:60],n
def rsearch(s,T0,p0,secs=60,Tm=6360,seed=0):
    TB.clear(); tabs(track(T0,p0),T0,n=(Tm-T0)//20+2)
    with mp.get_context('fork').Pool(4) as pool: R=pool.map(rnd,[(s.tobytes(),T0,p0,seed*100+i,secs,Tm) for i in range(4)],chunksize=1)
    r=sorted([b for x in R for b in x[0]],key=lambda b:-b[0]); return r,sum(x[1] for x in R)
if __name__=='__main__':
    b,T,p=pickle.load(open('s0.p','rb')); s=np.frombuffer(b,cr.SM).copy(); r,n=rsearch(s,T,p,45); print(n,[round(x[0]) for x in r[:12]]); print(desc(r[0])); pickle.dump(r,open('rs3.p','wb'))
    R=refine(s,T,p,[x[1] for x in distinct(r,4)],secs=45,lo=T+10)
    for x in R: print(x[3],desc(x))
    pickle.dump(R,open('rf_b.p','wb')); print([[round(float(q),1) for q in m] for m in R[0][2][3]])
