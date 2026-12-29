from ann import *
def rnd(rng,lo,tmax):
    A=[];t=lo+int(rng.integers(0,40)); n=int(rng.integers(3,9))
    for i in range(n):
        A.append((t,rng.uniform(-1.9,-.1),rng.uniform(-.45,.3))); t+=47+int(rng.integers(0,60))
        if t>tmax-45: break
    return A
def job(j):
    sb,T0,p0,rate,seed,secs,plan,hot,lo,y0=j; s=np.frombuffer(sb,cr.SM).copy(); tr=track(T0,p0,rate); eyes(tr,T0); a,b=trange(tr,T0); lo=lo or T0+2; rng=np.random.default_rng(seed)
    if plan is None:
        # best of a batch of random plans
        L=[rnd(rng,lo,b) for _ in range(300)]; plan=max(L,key=lambda q:evalx(s,q,a,b)[0])
    v,P,t,n,e=ann(s,plan,lo,a,b,secs,hot,seed,y0=y0,L0=T0); r=simplan(s,P,tr,step=3); return (r[0],P,r[1:],v,n,seed)
def multi(s,T0,p0,plans,secs,N,hot=60,seed=0,rate=1.,lo=0,y0=-.78):
    with mp.get_context('fork').Pool(4) as pool: r=pool.map(job,[(s.tobytes(),T0,p0,rate,seed+i,secs,plans[i%len(plans)] if plans else None,hot,lo,y0) for i in range(N)],chunksize=1)
    return sorted(r,key=lambda b:-b[0])
if __name__=='__main__':
    st,secs,N,hot,seed,out=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]),sys.argv[6]
    pl=[x[1] for x in pickle.load(open(sys.argv[7],'rb'))][:int(sys.argv[8])] if len(sys.argv)>7 else None
    b,T_,p=pickle.load(open(st,'rb')); s=np.frombuffer(b,cr.SM).copy(); R=multi(s,T_,p,pl,secs,N,hot,seed)
    for x in R[:8]: print('C%.0f n%d s%d'%(x[3],x[4],x[5]),desc(x) if x[0] else x[:3])
    pickle.dump(R,open(out,'wb'))
