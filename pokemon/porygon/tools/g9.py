from ev import *
from multiprocessing import Pool
import time
def go(a):
    sd,mr,P2,PH0,PH1=a; rnd=random.Random(sd); L.setwho(1); L.setsep(0); out=[]; t0=time.time()
    P1=(2313,2597,.85); P3=(2432,2687,4.19)
    def f(v): 
        q=[v[0],v[1],v[2],v[3],*P1,v[4],v[7],v[8],3.4,v[5],*P3,min(.99,v[4]+.094)]; return sc(q),q
    while time.time()-t0<11:
        B=-1e9
        for k in range(60):
            v=[rnd.uniform(*mr),rnd.uniform(*PH0),rnd.uniform(-.1,.25),rnd.uniform(.02,.26),rnd.uniform(.6,.75),rnd.random(),rnd.random(),rnd.uniform(2350,2600),rnd.uniform(2950,3250)]; s,q=f(v)
            if s>B: B,V=s,v
        C,W=B,V
        for k in range(900):
            t=10**(-1.4*rnd.random()); z=list(W)
            for i,sg in enumerate((.02,.15,.06,.05,.08,.3,.3,40,40)):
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
    J=[(i,(m-.002,m+.002),(0,0,0),(c-.03,c+.03 if c<.97 else 1),0) for i,(m,c) in enumerate((m,c) for m in(4.268,4.276,4.284,4.292) for c in (.8,.9,.98))]
    with Pool(4) as p: R=p.map(go,J,chunksize=1)
    for j,r in zip(J,R):
        r.sort(key=lambda x:-x[1]); print(j[1],j[3],len(r)); [print('   ',round(x[0]),*x[1:]) for x in r[:2]]
