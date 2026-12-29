from ef import *; import time
def tb(fn,lo,hi):
    L=[l for l in pickle.load(open(fn,'rb')) if l[1]==1 and lo<=l[0]<=hi]; m=[l[2] for l in L]; return np.array(m),np.array([l[4] for l in L]),np.array([l[3] for l in L])
Z1=tb('/tmp/w/z1.lk',960,1560); Z2=tb('/tmp/w/z2.lk',960,1560)
# cp varies along the two runs: linear extrapolate between them to any cp
def eye2(m,c):
    a,b=[np.array([np.interp(m,Z[0],Z[1][:,i]) for i in range(3)]) for Z in(Z1,Z2)]; ca,cb=np.interp(m,Z1[0],Z1[2]),np.interp(m,Z2[0],Z2[2])
    if abs(ca-cb)<.15: return a
    return b+(a-b)*(c-cb)/(ca-cb)
PB,YB=np.array([932.18,43.56,1307.05]),-2.042; PC,YC=np.array([1461.32,75.29,-353.65]),0.
W=[(PA,YA),(PD,YD),(PB,YB),(PC,YC)]
def f4(q):
    m,c,yaw,pit=q[:4]; return sc(ev(eye2(m,c),yaw,pit,[(ME[min(337,max(0,round(q[4+i]/.8)))],*W[i]) for i in range(4)]),[1200]*4)
if __name__=='__main__':
    sd=int(sys.argv[1]); TL=float(sys.argv[2]); random.seed(sd); t0=time.time(); g=random.gauss; best={}; n=0
    BM=[(.26,.4),(.4,.55),(.64,.75),(.75,.87),(.87,.99)]; PR=[(0,1),(0,2),(1,2),(2,3),(0,3)]; k=sd*7
    while time.time()-t0<TL:
        k+=1; b=BM[k%5]; pr=PR[(k//5)%5]; pop=[]
        for _ in range(400):
            m=random.uniform(*b); c=random.random(); E=eye2(m,c); an=[math.atan2(W[i][0][0]-E[0],W[i][0][2]-E[2]) for i in pr]; d=(an[1]-an[0]+math.pi)%(2*math.pi)-math.pi
            q=[m,c,an[0]+d*random.random(),g(0,.06)]+[random.choice([136.,random.uniform(0,269)]) for _ in range(4)]; r=f4(q); pop.append((r[0]*.7+r[1]*.3,r[0],q)); n+=1
        pop.sort(key=lambda x:-x[0]); pop=pop[:50]
        for it in range(1800):
            q=list(pop[int(50*random.random()**2)][2]); s=10**random.uniform(-2.5,0); q[0]=min(b[1],max(b[0],q[0]+g(0,.05*s))); q[1]=min(1,max(0,q[1]+g(0,.2*s))); q[2]+=g(0,.06*s); q[3]=min(.3,max(-.4,q[3]+g(0,.04*s)))
            for i in range(4,8):
                if random.random()<.3: q[i]=min(269,max(0,q[i]+g(0,10*s)))
                if random.random()<.05: q[i]=random.choice([135.2,136.])
            r=f4(q); n+=1; v=r[0]*.7+r[1]*.3
            if v>pop[-1][0]: pop[-1]=(v,r[0],q); pop.sort(key=lambda x:-x[0])
        x=pop[0]; 
        if x[1]>best.get((b),(0,0))[1]: best[b]=x
    print(n); 
    for b,x in sorted(best.items()): r=f4(x[2]); print(b,x[1],[round(v,3) for v in x[2]],[(int(z[0]),int(z[4])) for z in r[3]],flush=True)
