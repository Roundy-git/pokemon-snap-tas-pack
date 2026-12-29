from ev import *
from multiprocessing import Pool
import time
def go(a):
    sd,mr,P2,PH0,PH1=a; rnd=random.Random(sd); L.setwho(1); L.setsep(0); out=[]; t0=time.time()
    P1=(2330,2586,.7); P3=P2[0]; Q2=P2[1]
    def f(v): 
        q=[v[0],v[1],v[2],v[3],*P1,v[4],v[7],v[8],P2[2],P2[3],*P3,v[4]+P2[4]]; return sc(q),q
    while time.time()-t0<9:
        B=-1e9
        for k in range(60):
            v=[rnd.uniform(*mr),rnd.uniform(*PH0),rnd.uniform(-.1,.25),rnd.uniform(.02,.26),rnd.uniform(.6,.75),rnd.random(),rnd.random(),*Q2]; s,q=f(v)
            if s>B: B,V=s,v
        C,W=B,V
        for k in range(900):
            t=10**(-1.4*rnd.random()); z=list(W)
            for i,sg in enumerate((.02,.15,.06,.05,.08,.3,.3,0,0)):
                if rnd.random()<.5: z[i]+=sg*t*rnd.gauss(0,1)
            z[0]=min(mr[1],max(mr[0],z[0])); z[1]=min(PH0[1],max(PH0[0],z[1])); z[4]=min(.75,max(.6,z[4]))
            for i in(5,6): z[i]=min(.999,max(0,z[i]))
            s,q=f(z)
            if s>C or rnd.random()<math.exp((s-C)/(40*(1-k/900)+.1)):
                C,W=s,z
                if s>B: B,V=s,z
        s,q=f(V); r=score(q); out.append((B,r[1],[round(x,3) for x in V],[o[2:4] for o in r[2]],P2[0]))
    return out
if __name__=='__main__':
    C={'d':((2433,2686,4.01),(2422,2979),5.16,.2,0.),'g':((2451,2677,4.4),(2505,2931),4.79,.11,-.016),'f':((2451,2674,4.22),(2407,3009),5.35,.1,-.02),'y':((2432,2687,4.16),(2466,2943),4.83,.1,0.)}
    J=[(i,m,C[a],c,a) for i,(a,m,c) in enumerate((a,m,c) for a in C for m in((4.266,4.27),(4.274,4.278),(4.281,4.285)) for c in((.7,.8),(.8,.9),(.9,1)))]
    with Pool(4) as p: R=p.map(go,J,chunksize=1)
    for j,r in zip(J,R):
        r.sort(key=lambda x:-x[1]); print(j[4],j[1],j[3],len(r),round(r[0][0]),*r[0][1:4])
