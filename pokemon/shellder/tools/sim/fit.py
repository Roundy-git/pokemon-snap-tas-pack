# fit rides to a target: k offsets and photo q,l
import sys;A_=sys.argv;sys.argv=['x']
exec(open('/tmp/sh/s/con.py').read().split("print('lat")[0])
rng=np.random.default_rng(int(A_[1])); tgt=eval(A_[2]) # (k1,k2,k3,k4 or None, q,l)
def ride(v):
    q,l=1.7,v[0]; L=[None]*4;t0=None;n=0
    while n<1100:
        x,z=pos(q,l)
        for i in range(4):
            if L[i] is None and (x-SP[i][0])**2+(z-SP[i][2])**2+1e4<1e6:
                L[i]=n
                if t0 is None:t0=n
        if L[0] is not None and n-L[0]>=v[8]: break
        if t0 is None: th=v[1]
        else:
            m=n-t0; th=v[2] if m<v[3] else v[4] if m<v[3]+v[5] else v[6]
        q+=.0015*(1+.25*math.cos(th)); l=min(1,max(0,l+.005*math.sin(th))); n+=1
        if q>2.6:return None
    return [None if a is None else n-a for a in L],q,l
def cost(v):
    r=ride(v)
    if r is None:return 1e9,r
    k,q,l=r;c=0
    for a,b in zip(k,tgt[0]):
        if b is not None: c+=(300 if a is None else abs(a-b))**1
    return c+abs(q-tgt[1])/.0018+abs(l-tgt[2])*40,r
best=(1e9,)
for rs in range(3):
    v=np.array([rng.random(),rng.uniform(-2,2),rng.uniform(-2,2),30,0,60,0,0,tgt[0][0]]);c,r=cost(v)
    for it in range(2500):
        w=v.copy();s=10**(-1.5*rng.random())
        for j in rng.choice(9,2): w[j]+=[.4,1,1,30,1,30,1,0,4][j]*s*rng.normal()
        w[0]=min(1,max(0,w[0]));d,e=cost(w)
        if d<c or rng.random()<math.exp((c-d)/(8*(1-it/2500)+.05)): v,c,r=w,d,e
        if c<best[0]: best=(c,r,v.round(2).tolist())
print(best)
