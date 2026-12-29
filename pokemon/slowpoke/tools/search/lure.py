import numpy as np,math,sys
sys.path[:0]=['/tmp/w']
from stuck import bad,E2
# geometric search: smallest distance to the waterline when crossing the trigger circle, apples can only rest >=dmin inland south of z=-1790, anywhere on land north of it
SH=lambda z:5497.53+(-2018.5-z)*.0329
W=lambda x,z:x<SH(z) if z<-1795 else bad(x,z)
R=474.3
def run(A,step=6.6):
    x,z=5631.6,-2260.9
    for ax,az,mv in A:
        if math.hypot(ax-x,az-z)>600: return None,(x,z)
        n=0
        while n<mv:
            dx,dz=ax-x,az-z; D=math.hypot(dx,dz)
            if D<=90: break
            ux,uz=dx/D,dz/D
            if W(x+ux*67.5,z+uz*67.5) or z+uz*67.5<-2690: break
            x+=ux*step; z+=uz*step; n+=step
            if math.hypot(x-E2[0],z-E2[1])<R: return x-SH(z),(x,z)
    return None,(x,z)
def cost(A):
    d,p=run(A)
    return d if d is not None else 200+max(0,p[0]-SH(p[1]))
def rnd(rng,dm):
    while 1:
        z=rng.uniform(-2660,-1500); x=rng.uniform(5380,5750)
        if (z<-1795 and x>=SH(z)+dm) or (z>=-1795 and not bad(x,z)): return (x,z,rng.choice([150,200,300,600]))
rng=np.random.default_rng(int(sys.argv[1]))
import time
for dm in (0.,20,60,100):
    for n in (2,3,4,5):
        best=(1e9,None); t=time.time()
        while time.time()-t<3.2:
            if best[1] is None or rng.random()<.1: A=[rnd(rng,dm) for _ in range(n)]
            else:
                A=[list(a) for a in best[1]]; i=rng.integers(n)
                if rng.random()<.25: A[i]=list(rnd(rng,dm))
                else:
                    k=10**(-2.5*rng.random()); a=A[i]; a[0]+=rng.normal()*60*k; a[1]+=rng.normal()*150*k; a[2]=max(100,a[2]+rng.normal()*100*k)
                    if (a[1]<-1795 and a[0]<SH(a[1])+dm) or (a[1]>=-1795 and bad(a[0],a[1])) or a[1]<-2690: continue
            c=cost(A)
            if c<=best[0]: best=(c,A)
        print('apples rest >=%d inland, %d apples: crosses %.2f from the water'%(dm,n,best[0]),[[round(float(v)) for v in a] for a in best[1]] if n>=4 else '',flush=True)
