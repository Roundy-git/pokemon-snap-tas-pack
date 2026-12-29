from h5 import *
X=pickle.load(open('st/h7.p','rb')); TR=X[0][5]; T=TK[TR[0]]; print(X[0][3])
def one(a):
    t6,sd=a; g=np.random.default_rng(sd); tr=list(TR); tr[4]=int(t6*2); O={}; t0=time.time()
    while time.time()-t0<20:
        m=round(g.uniform(.378,.425),4); e=eyeT(m,T); s,mt=compose('cave',4,mons3(tr),e); f=lambda y,p:fast(s,e,at_of(e,y,p),mt)
        v=np.array([-1.325+(m-.3929)*-3.4+g.normal()*.008,g.uniform(-.03,.02)]); c=f(*v); q=lambda r:0 if r.idx or not r.framed else r.total+.01*(r.clr[0]+r.clr[1]+r.clr[2]); C=q(c)
        for i in range(260):
            w=v+g.normal(size=2)*g.choice([.0005,.002,.008]); d=f(*w); 
            if q(d)>=C or g.random()<math.exp((q(d)-C)/(6*(1-i/260)+.1)): v,C,c=w,q(d),d
            k=round(m,3)
            if d.idx==0 and d.framed and d.total>=O.get(k,(0,))[0]: O[k]=(d.total,tuple(d.clr[:3]),round(w[0],4),round(w[1],4))
    return t6,O
if __name__=='__main__':
    with Pool(4) as P: X=P.map(one,[(t,s) for t in (6.5,7.0,6.0,7.5) for s in (0,1)],chunksize=1)
    for t in (6.5,7.0,6.0,7.5):
        D={}
        for a,O in X:
            if a==t:
                for k,v in O.items(): D[k]=max(D.get(k,(0,)),v)
        print(t,{k:v[0] for k,v in sorted(D.items()) if v[0]>=6580},[ (k,v) for k,v in sorted(D.items()) if v[0]>=6590][:4])
