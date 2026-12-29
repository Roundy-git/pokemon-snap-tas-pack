import sys
from h1 import *
CF={'cur':((2315,2606,.72),(2439,2690,4.05),None),'curP2':((2315,2606,.72),(2439,2690,4.05),(2461,2959,5.37)),
'p3_2465':((2322,2612,.72),(2465,2690,4.05),None),'p1fwd':((2340,2580,.6),(2439,2690,4.05),None),
'r':((2345,2600,.6),(2470,2690,4.2),None),'p1back':((2310,2630,.9),(2450,2680,4.2),None),'P3f':((2321,2586,.71),(2459,2677,4.4),None),'d':((2326,2581,.72),(2465,2655,4.4),None)}
def go2(a):
    nm,sd=a; P1,P3,P2=CF[nm]; rnd=random.Random(sd); L.setwho(1); L.setsep(0); t0=time.time(); BB=(-1e9,)
    B0=[4.272,.9,.17,.23,*P1,.66,*(P2 or(2430,2940,4.8)),.1,*P3,0]; free=[0,1,2,3,7]+([8,9,10,11] if not P2 else [11])
    while time.time()-t0<22:
        B=-1e9
        for k in range(120):
            v=lim([b+(1.6*s*rnd.gauss(0,1) if i in free else 0) for i,(b,s) in enumerate(zip(B0,SG))],(4.255,4.285)); s=f(v)
            if s>B: B,V=s,v
        C,W=B,V; N=2500
        for k in range(N):
            t=10**(-1.7*rnd.random()); z=lim([w+(sg*t*rnd.gauss(0,1) if i in free and rnd.random()<.5 else 0) for i,(w,sg) in enumerate(zip(W,SG))],(4.255,4.285)); s=f(z)
            if s>C or rnd.random()<math.exp((s-C)/(40*(1-k/N)+.1)):
                C,W=s,z
                if s>B: B,V=s,z
        r=score(V[:15]+[min(.99,V[7]+V[15])])
        if r[1]>BB[0]: BB=(r[1],[round(x,3) for x in V[:12]],[o[2:4] for o in r[2]])
    return nm,BB
if __name__=='__main__':
    with Pool(4) as p:
        for r in p.imap(go2,[(n,1) for n in CF],chunksize=1): print(*r)
