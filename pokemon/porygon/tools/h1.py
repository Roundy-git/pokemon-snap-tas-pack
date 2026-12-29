from ev import *
from multiprocessing import Pool
import time
# v: m cp yo po | x1 z1 y1 s1 | x2 z2 y2 s2 | x3 z3 y3 s3(offset to s1)
SG=(.012,.12,.05,.05, 25,25,.3,.03, 40,40,.8,.25, 25,25,.3,.03)
def lim(v,mr):
    v[0]=min(mr[1],max(mr[0],v[0])); v[1]=min(1,max(.6,v[1])); v[7]=min(.72,max(.62,v[7])); v[11]%=1; v[15]=min(.03,max(-.03,v[15]))
    return v
def f(v): return sc(v[:15]+[min(.99,v[7]+v[15])])
def go(a):
    sd,mr=a; rnd=random.Random(sd); L.setwho(1); L.setsep(145); out=[]; t0=time.time()
    B0=[4.272,.9,.17,.23,2325,2590,.7,.66,2440,2950,4.8,.2,2440,2684,4.2,0]
    while time.time()-t0<50:
        B=-1e9
        for k in range(150):
            v=lim([b+1.6*s*rnd.gauss(0,1) for b,s in zip(B0,SG)],mr); s=f(v)
            if s>B: B,V=s,v
        C,W=B,V; N=6000
        for k in range(N):
            t=10**(-1.7*rnd.random()); z=lim([w+(sg*t*rnd.gauss(0,1) if rnd.random()<.35 else 0) for w,sg in zip(W,SG)],mr); s=f(z)
            if s>C or rnd.random()<math.exp((s-C)/(40*(1-k/N)+.1)):
                C,W=s,z
                if s>B: B,V=s,z
        r=score(V[:15]+[min(.99,V[7]+V[15])]); out.append((B,r[1],[round(x,3) for x in V],[o[2:4] for o in r[2]]))
    return out
if __name__=='__main__':
    with Pool(4) as p: R=p.map(go,[(1,(4.255,4.27)),(2,(4.265,4.28)),(3,(4.255,4.285)),(4,(4.23,4.26))])
    for r in R: r.sort(key=lambda x:-x[1]); print(len(r)); [print('  ',round(x[0]),*x[1:]) for x in r[:4]]
