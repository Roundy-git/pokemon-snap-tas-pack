from sc2 import *; import random,time
PM=np.array([p[0] for p in PATH]); PE=np.array([p[1] for p in PATH])
def eyei(m):
    i=np.searchsorted(PM,m); i=min(max(i,1),len(PM)-1)
    if int(PM[i-1])!=int(PM[i]): return list(PE[i-1 if abs(PM[i-1]-m)<abs(PM[i]-m) else i])
    a=(m-PM[i-1])/(PM[i]-PM[i-1]); return list(PE[i-1]*(1-a)+PE[i]*a)
def make(q):
    m,dy,pi,t5,t3,t4=q; E=eyei(m); b=int(m); P=LP[b][0]; y=math.atan2(P[2]-E[0],P[4]-E[2]); return mk(b,E,aim(E,y+dy,pi),[(0,t5),(1,t3),(2,t4)])
h=lambda x:round(x*2)/2
if __name__=='__main__':
    rnd=random.Random(int(sys.argv[1])); T0=time.time(); best=[]
    def rq(): return [rnd.uniform(5.7,5.95),rnd.uniform(-.05,.06),rnd.uniform(-.06,.05),h(rnd.uniform(92,112) if rnd.random()<.6 else rnd.uniform(155,180)),h(rnd.uniform(76,180)),h(rnd.uniform(76,180))]
    def mut(q):
        s=rnd.choice([1,.4,.12]); q=list(q); q[0]+=rnd.gauss(0,.02*s); q[1]+=rnd.gauss(0,.01*s); q[2]+=rnd.gauss(0,.01*s)
        for i in(3,4,5):
            if rnd.random()<.5: q[i]=h(q[i]+rnd.gauss(0,10*s))
        return q
    pop=[]; n=0
    while time.time()-T0<float(sys.argv[2]):
        Q=[rq() for _ in range(1200)] if n==0 else [mut(rnd.choice(pop[:60])[1]) for _ in range(1000)]+[rq() for _ in range(200)]
        R=prun([make(q) for q in Q]); n+=1
        pop+=[(r['score'],q,r['same'],r['clr'][:3],r['tot'][:3],r['pic'][0]) for r,q in zip(R,Q)]; pop.sort(key=lambda x:-x[0]); pop=pop[:400]; print(n,pop[0][0],round(time.time()-T0),flush=True)
    pickle.dump(pop,open('/srv/lp/opt.p','wb'))
    for p in pop[:12]: print(p[0],[round(x,4) for x in p[1]],p[2:])
    from collections import Counter; print(Counter(p[0] for p in pop))
