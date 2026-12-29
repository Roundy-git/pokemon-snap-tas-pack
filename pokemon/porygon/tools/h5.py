import sys
from h1 import *
P2_=(2416,2990,5.4)
CF={'real':((2306,2607,.83),(2443,2675,4.53),P2_,.078),'sync':((2306,2607,.83),(2443,2675,4.53),P2_,0),'early':((2306,2607,.83),(2443,2675,4.53),P2_,-.06),'yaw':((2306,2607,.83),(2443,2675,2.6),P2_,0),
'yawb':((2306,2607,0.4),(2443,2675,4.53),P2_,0),'P3far':((2306,2607,.83),(2450,2690,4.3),P2_,0),'P3late.2':((2306,2607,.83),(2443,2675,4.53),P2_,.2),'P2free':((2306,2607,.83),(2443,2675,4.53),None,0)}
def go2(a):
    nm,sd=a; P1,P3,P2,OF=CF[nm]; rnd=random.Random(sd); L.setwho(1); L.setsep(0); t0=time.time(); BB=(-1e9,)
    B0=[4.272,.9,.17,.23,*P1,.66,*(P2 or(2430,2940,4.8)),.1,*P3,OF]; free=[0,1,2,3,7]+([8,9,10,11] if not P2 else [11])
    while time.time()-t0<22:
        B=-1e9
        for k in range(120):
            v=lim([b+(1.6*s*rnd.gauss(0,1) if i in free else 0) for i,(b,s) in enumerate(zip(B0,SG))],(4.25,4.28)); s=sc(v[:15]+[min(.99,v[7]+OF)])
            if s>B: B,V=s,v
        C,W=B,V; N=2500
        for k in range(N):
            t=10**(-1.7*rnd.random()); z=lim([w+(sg*t*rnd.gauss(0,1) if i in free and rnd.random()<.5 else 0) for i,(w,sg) in enumerate(zip(W,SG))],(4.25,4.28)); s=sc(z[:15]+[min(.99,z[7]+OF)])
            if s>C or rnd.random()<math.exp((s-C)/(40*(1-k/N)+.1)):
                C,W=s,z
                if s>B: B,V=s,z
        r=score(V[:15]+[min(.99,V[7]+V[15])])
        if r[1]>BB[0]: BB=(r[1],[round(x,3) for x in V[:12]],[o[2:4] for o in r[2]])
    return nm,BB
if __name__=='__main__':
    with Pool(4) as p:
        for r in p.imap(go2,[(n,1) for n in CF],chunksize=1): print(*r)
