from k3 import *
import random,time
from concurrent.futures import ProcessPoolExecutor
mg.terrain(False)
# leader at origin distance 251 from cart; flyers at remaining distance r, bearing b (from leader), facing the leader
def build(q):
    ly,r1,b1,r2,b2,t1,t2,vy,vp=q; E=(0.,100.,0.); L=(0.,0.,251.); M=[('hit',.7,*L,ly)]
    for r,b,t in((r1,b1,t1),(r2,b2,t2)): M.append(('pulse',t%60,L[0]+r*math.sin(b),0.,L[2]+r*math.cos(b),b+math.pi))
    return E,vy,vp,M
def ok(q): return abs((q[2]+math.pi)%(2*math.pi)-math.pi)<=2.23 and abs((q[4]+math.pi)%(2*math.pi)-math.pi)<=2.23 and 40<=q[1]<=295 and 40<=q[3]<=295
def go(a):
    seed,T,sep=a; R=random.Random(seed); B=(0,None); t0=time.time(); out=[]
    while time.time()-t0<T:
        q=[R.uniform(-3.1,3.1),R.uniform(60,250),R.choice((-1,1))*R.uniform(1,2.2),R.uniform(60,250),R.choice((-1,1))*R.uniform(1,2.2),R.uniform(0,60),R.uniform(0,60),R.uniform(-.2,.2),R.uniform(-.05,.2)]; v=-1; s=1.
        for i in range(1500):
            p=[x+R.gauss(0,1)*s*w for x,w in zip(q,(.5,30,.3,30,.3,8,8,.05,.05))]
            if not ok(p): continue
            # flyers can't overlap (keep sep apart)
            x=[(p[1]*math.sin(p[2]),p[1]*math.cos(p[2])),(p[3]*math.sin(p[4]),p[3]*math.cos(p[4]))]
            if math.dist(*x)<sep: continue
            sc,so,o=mg.score(*build(p),want=0); w=max(sc,so if so<2000 else 0)
            if w>=v: v,q=w,p
            s=max(.05,s*.997)
        out.append((v,q))
    out.sort(key=lambda r:-r[0]); return sep,out[:3]
if __name__=='__main__':
    with ProcessPoolExecutor(4) as ex: Rr=list(ex.map(go,[(s*10+i+50,42,s) for s in(60,90) for i in(1,2)]))
    for sep,o in Rr:
        for v,q in o[:2]: print(sep,v,[round(x,2) for x in q],mg.score(*build(q))[2][:,3].tolist())
    pickle.dump(Rr,open(W+'db2.p','wb'))
    from ph import prun,photo
    T=[max((x for s,o in Rr if s==sp for x in o),key=lambda x:x[0]) for sp in(60,90)]
    P=[photo(*build(q)) for v,q in T]
    for r in prun(P): print('GAME',r['score'],r['same'],r['px'][:3],r['tot'][:3])
