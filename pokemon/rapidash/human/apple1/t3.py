# t3.py seed secs : best 3-apple layouts (left+right stopped by one bounce K2), simulated scorer; params gap, g, K2, dK, p, la
from mm import *
sd,sec=int(sys.argv[1]),float(sys.argv[2]); rng=np.random.RandomState(sd); T0=time.time(); H={}
def val(x):
    gap,g,K2,K,p,la=x
    if not(44<=gap<=52 and 1<=g<=9 and 290<=K2<=302 and K2+10<=K<=K2+40 and K%2==0 and 1.205<=p<=1.255 and -.4<=la<=.7) or K-(K2-gap)>126: return -9e3
    return sc((55+g,K-K2),(K2-gap-4,K-K2+gap),(K2-4,K-K2),p,la,'L',4,(-.035,-.01))
n=0
while time.time()-T0<sec:
    c=[47,rng.randint(1,7),rng.randint(294,299),2*rng.randint(155,163),1.215+.03*rng.rand(),.4*rng.rand()]; v=val(c); t=60.
    while t>4 and time.time()-T0<sec:
        x=list(c); i=rng.randint(6); x[i]+=[rng.choice([-1,1]),rng.choice([-1,1]),rng.choice([-1,1]),rng.choice([-2,2]),.004*rng.randn(),.08*rng.randn()][i]; w=val(x); n+=1; t*=.985
        if w>v or rng.rand()<math.exp((w-v)/t): c,v=x,w; H[tuple(int(q) for q in x[:4])]=max(H.get(tuple(int(q) for q in x[:4]),(-9e9,)),(w,x))
L=sorted(H.values(),key=lambda a:-a[0]); pickle.dump(L[:60],open('t3_%d.p'%sd,'wb')); print(n,[(round(v),[int(q) for q in x[:4]],round(x[4],4),round(x[5],2)) for v,x in L[:5]])
