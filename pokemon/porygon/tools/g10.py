from ev import *
from multiprocessing import Pool
import time
def go(a):
    sd,mr,P2,PH0,PH1=a; rnd=random.Random(sd); L.setwho(1); L.setsep(0); out=[]; t0=time.time()
    P1=(2313,2597,.85); P3=(2432,2687,4.19)
    def f(v): 
        q=[v[0],v[1],v[2],v[3],*P1,v[4],v[7],v[8],3.4,v[5],*P3,min(.99,v[4]+.094)]; return sc(q),q
    while time.time()-t0<7:
        B=-1e9
        for k in range(60):
            v=[rnd.uniform(*mr),rnd.uniform(*PH0),rnd.uniform(-.1,.25),rnd.uniform(.02,.26),rnd.uniform(.6,.75),rnd.random(),rnd.random(),rnd.uniform(P2[0]-12,P2[0]+12),rnd.uniform(P2[1]-12,P2[1]+12)]; s,q=f(v)
            if s>B: B,V=s,v
        C,W=B,V
        for k in range(900):
            t=10**(-1.4*rnd.random()); z=list(W)
            for i,sg in enumerate((.02,.15,.06,.05,.08,.3,.3,40,40)):
                if rnd.random()<.5: z[i]+=sg*t*rnd.gauss(0,1)
            z[0]=min(mr[1],max(mr[0],z[0])); z[1]=min(PH0[1],max(PH0[0],z[1])); z[4]=min(.75,max(.6,z[4]))
            z[7]=min(P2[0]+15,max(P2[0]-15,z[7])); z[8]=min(P2[1]+15,max(P2[1]-15,z[8]))
            for i in(5,6): z[i]=min(.999,max(0,z[i]))
            s,q=f(z)
            if s>C or rnd.random()<math.exp((s-C)/(40*(1-k/900)+.1)):
                C,W=s,z
                if s>B: B,V=s,z
        s,q=f(V); r=score(q); out.append((B,r[1],[round(x,3) for x in V],[o[2:4] for o in r[2]],P2))
    return out
if __name__=='__main__':
    J=[(i,(4.27,4.28),p,(.83,.91),0) for i,p in enumerate((x,z) for z in(2900,2940,2980,3020,3060) for x in (2340,2380,2420,2460,2500,2540))]
    with Pool(4) as p: R=p.map(go,J,chunksize=1)
    for j,r in zip(J,R):
        r.sort(key=lambda x:-x[1]); print(j[2],len(r),round(r[0][0]),*r[0][1:4])
