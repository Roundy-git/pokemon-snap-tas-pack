from opt import *
def cont(r):
    c=[min(x,768) for x in r['clr'][:3]]; t=r['tot'][:3]
    v=[(200+800*(a-4)/764)*min(1,a/b) if a>=4 and b>0 else 0 for a,b in zip(c,t)]
    if r['pic'][0]==0: return -1
    return 2*(v[0]+1000)+v[1]+v[2]
rnd=random.Random(int(sys.argv[1])); T0=time.time(); pop=[]; LIM=float(sys.argv[2]); n=0
def rq(): return [rnd.uniform(5.72,5.9),rnd.uniform(-.03,.06),rnd.uniform(-.06,.05),h(rnd.uniform(85,185)),h(rnd.uniform(76,180)),h(rnd.uniform(76,180))]
def mut(q):
    s=rnd.choice([1,.4,.15,.05]); q=list(q); q[0]+=rnd.gauss(0,.02*s); q[1]+=rnd.gauss(0,.012*s); q[2]+=rnd.gauss(0,.012*s)
    for i in(3,4,5):
        if rnd.random()<.4: q[i]=h(q[i]+rnd.gauss(0,12*s))
    return q
while time.time()-T0<LIM:
    Q=[rq() for _ in range(1500)] if n==0 else [mut(rnd.choice(pop[:80])[1]) for _ in range(1350)]+[rq() for _ in range(150)]
    R=prun([make(q) for q in Q],n=int(sys.argv[3])); n+=1
    pop+=[(cont(r),q,r['score'],r['same'],r['clr'][:3],r['tot'][:3],r['pic'][0]) for r,q in zip(R,Q)]; pop.sort(key=lambda x:-x[0]); pop=pop[:600]
    print(n,round(pop[0][0]),max(p[2] for p in pop),round(time.time()-T0),flush=True); pickle.dump(pop,open('/srv/lp/opt2_%s.p'%sys.argv[1],'wb'))
