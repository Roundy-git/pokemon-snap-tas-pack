from ev import *
from multiprocessing import Pool
import time
def lay(v):
    F=(v[0],v[1]); p=(2136,2007); d=math.dist(p,F); P1=(F[0]+(p[0]-F[0])*80/d,F[1]+(p[1]-F[1])*80/d); P3=(F[0]+80*math.sin(v[2]),F[1]+80*math.cos(v[2])); return F,P1,P3
def go(a):
    sd,P2=a; rnd=random.Random(sd); L.setwho(1); L.setsep(0)
    def f(v):
        F,P1,P3=lay(v)
        if math.dist(P1,P3)<150: return -9e3+math.dist(P1,P3)
        if math.dist((2136,2007),F)>590: return -9e3
        q=[v[3],v[4],v[5],v[6],*P1,math.atan2(F[0]-P1[0],F[1]-P1[1]),v[7],*P2,math.atan2(F[0]-P2[0],F[1]-P2[1]),v[8],*P3,math.atan2(F[0]-P3[0],F[1]-P3[1]),v[9]]; return sc(q),q
    g=lambda v:(lambda r:r if isinstance(r,tuple) else (r,None))(f(v))
    out=[]; t0=time.time()
    while time.time()-t0<45:
        B=(-1e9,None)
        for k in range(60):
            v=[rnd.uniform(2290,2400),rnd.uniform(2500,2590),rnd.uniform(.2,1.2),rnd.uniform(4.2,4.28),rnd.uniform(.85,1),rnd.uniform(-.05,.2),rnd.uniform(.1,.25),rnd.random(),rnd.random(),rnd.random()]; s=g(v)
            if s[0]>B[0]: B,V=s,v
        N=1500; C=B; W=V
        for k in range(N):
            t=10**(-1.3*rnd.random()); z=list(W)
            for i,sg in enumerate((25,25,.3,.02,.05,.05,.04,.25,.25,.25)):
                if rnd.random()<.4: z[i]+=sg*t*rnd.gauss(0,1)
            z[4]=min(1,max(.7,z[4])); z[3]=min(4.32,max(4.2,z[3]))
            for i in(7,8,9): z[i]=min(.999,max(0,z[i]))
            s=g(z)
            if s[0]>C[0] or rnd.random()<math.exp((s[0]-C[0])/(40*(1-k/N)+.1)): 
                C,W=s,z
                if s[0]>B[0]: B,V=s,z
        if B[1]: r=score(B[1]); out.append((B[0],r[1],[round(x,3) for x in V],[o[2:4] for o in r[2]],[round(x) for y in lay(V) for x in y],P2))
    return out
if __name__=='__main__':
    with Pool(4) as p: R=sum(p.map(go,[(1,(2500,2955)),(2,(2540,2960)),(3,(2520,3020)),(4,(2580,3000))],chunksize=1),[])
    R.sort(key=lambda r:-r[1])
    for r in R[:14]: print(round(r[0]),*r[1:])
    pickle.dump(R,open('g2.pk','wb'))
