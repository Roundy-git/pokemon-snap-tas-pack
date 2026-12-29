from opt import *; from ev import segs; import sys
def cont(r):
    c=[min(x,768) for x in r['clr'][:3]]; t=r['tot'][:3]
    v=[(200+800*(a-4)/764)*min(1,a/b) if a>=4 and b>0 else 0 for a,b in zip(c,t)]
    return -1 if r['pic'][0]==0 else 2*(v[0]+1000)+v[1]+v[2]
def setup(b,r):
    e5=b[5][0]; g={k:segs(r,k) for k in(3,4,5)}
    def ts(T): return [next(((T-a)/2 for a,z in g[k] if a<=T<z),-1) for k in(5,3,4)]
    return e5,ts
def optT(b,r,rate,lo=5.6,hi=6.0,dl=0,it=14,n=160,proc=1,seed=1):
    """rate = blocks per logic step; dl = max extra delay steps allowed"""
    e5,ts=setup(b,r); rnd=random.Random(seed); pop=[]
    def mk1(q): 
        T=e5+2*round(((q[0]-5)/rate+q[3])/2); return [q[0],q[1],q[2]]+[h(max(t,0)) if t>=0 else 1 for t in ts(T)]
    def ok(q): return ts(e5+2*round(((q[0]-5)/rate+q[3])/2))[0]>3
    def rq(): return [rnd.uniform(lo,hi),rnd.uniform(-.05,.08),rnd.uniform(-.08,.07),rnd.uniform(0,dl)]
    def mu(q):
        s=rnd.choice([1,.4,.15]); return [min(hi,max(lo,q[0]+rnd.gauss(0,.03*s))),q[1]+rnd.gauss(0,.015*s),q[2]+rnd.gauss(0,.015*s),min(dl,max(0,q[3]+rnd.gauss(0,15*s)))]
    for i in range(it):
        Q=[]
        for _ in range(n*30):
            q=rq() if i==0 or rnd.random()<.15 else mu(rnd.choice(pop[:50])[1])
            if ok(q): Q.append(q)
            if len(Q)>=n: break
        if not Q: return []
        R=prun([make(mk1(q)) for q in Q],n=proc)
        pop+=[(cont(x),q,x['score'],x['same'],mk1(q)[3:]) for x,q in zip(R,Q)]; pop.sort(key=lambda x:-x[0]); pop=pop[:3000]
    return pop
if __name__=='__main__':
    sd=int(sys.argv[4])
    for n in sys.argv[1].split(','):
        b,r,o=pickle.load(open('/srv/lp/s5/NF%s.p'%n,'rb'))
        p=optT(b,r,1/800.,dl=float(sys.argv[2]),it=int(sys.argv[3]),seed=sd)
        if p: print(n,round(p[0][0]),max(x[2] for x in p),[round(v,3) for v in p[0][1]],p[0][4],flush=True); pickle.dump(p,open('/srv/lp/s5/fin%s_%s_%d.p'%(n,sys.argv[2],sd),'wb'))
