from rob import *
# design search under noise. design=[m1,m3,m4,rel,p,la]; noise scale z
def draw(rng,n,z): return [(z*1.9*rng.randn(),z*2.3*rng.randn(),z*1.5*rng.randn(),z*2.0*rng.randn(),z*.004*rng.randn(),z*.03*rng.randn()) for _ in range(n)]
def ev1(a):
    rs2.L.setshp(0.); rs2.L.setmind(0.); D_,n,KP=a; m1,m3,m4,rel,p,la=D_; s1=int(round(m1+n[0])); s3=int(round(m3+n[1])); s2=int(round(m4+n[2])); r=int(round(rel+n[3])); p+=n[4]; la+=n[5]
    if s2<=r: s2=r+1 if r+1-s2<=1 else s2+20
    x=(s1,s3,s2,min(56+(s2-r-1),95)); b=(-9,)
    for kp in KP:
        for m in (0,1,2):
            for dy in np.arange(-.28,.281,.04):
                v=sc(x,kp,p,la,m,dy,-.03)
                if v>b[0]: b=(v,kp,m,dy,-.03)
    s=.025
    for _ in range(20):
        c=(b[1],b[2],b[3]+s*(np.random.rand()*2-1),b[4]+s*(np.random.rand()*2-1)); v=sc(x,c[0],p,la,c[1],c[2],c[3])
        if v>b[0]: b=(v,*c)
        s*=.92
    return b
def stat(v): v=sorted(v); return np.median(v),np.percentile(v,75),np.percentile(v,90)
if __name__=='__main__':
    T=time.time(); z,N,TL,seed=float(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]); rng=np.random.RandomState(seed); NS=draw(np.random.RandomState(5),N,z)
    KPof=lambda D_:[int(D_[2]+o) for o in (11,15,20)]
    P=[]; ST=eval(sys.argv[5]) if len(sys.argv)>5 else [[250,297,300,298,1.228,.15],[250,300,301,295,1.18,.4]]
    with Pool(4) as Q:
        while time.time()-T<TL:
            C=[]
            for _ in range(8):
                if len(P)<len(ST): D_=list(ST[len(P)+len(C)]) if len(P)+len(C)<len(ST) else list(ST[0])
                elif rng.rand()<.25: D_=[rng.uniform(240,260),rng.uniform(288,306),0,0,rng.uniform(1.12,1.24),rng.uniform(-.5,.8)]; D_[2]=D_[1]+rng.uniform(-6,10); D_[3]=D_[2]-rng.uniform(1.5,6)
                else:
                    D_=list(P[min(int(rng.exponential(3)),len(P)-1)][1]); s=10**(-rng.uniform(0,1)); 
                    for j,w in enumerate((6,6,5,4,.03,.3)):
                        if rng.rand()<.5: D_[j]+=w*s*rng.randn()
                C.append(D_)
            O=Q.map(ev1,[(D_,n,KPof(D_)) for D_ in C for n in NS],chunksize=4)
            for i,D_ in enumerate(C): v=[o[0] for o in O[i*N:(i+1)*N]]; st=stat(v); P.append((.5*st[0]+.5*st[2],D_,st))
            P.sort(key=lambda t:-t[0]); 
    print(len(P)); 
    for s,D_,st in P[:8]: print(round(s),[round(float(x),3) for x in D_],'median %d p75 %d p90 %d'%st)
    pickle.dump(P[:40],open('des_%s_%d.p'%(sys.argv[1],seed),'wb'))
