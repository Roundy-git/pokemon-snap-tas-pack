from d4 import *
NS=np.random.RandomState(3).randn(24,8); ST=float(sys.argv[2])
def one(a):
    s1,s3,i2,kp,p,la,n=a; s1=int(round(s1+ST*1.2*n[0])); s3=int(round(s3+ST*1.25*n[6])); kp=int(round(kp))
    return best3((s1,s3,(184,int(round(i2+ST*n[5]))),(kp,),p+(kp-306)*.0017+ST*.0055*n[3],la+.03*n[4]))[0]
if __name__=='__main__':
    T=time.time(); rng=np.random.RandomState(int(sys.argv[1])); P=[]; G=24
    with Pool(4) as Q:
        while time.time()-T<50:
            C=[]
            for _ in range(12):
                if len(P)<48 or rng.rand()<.2: c=[rng.uniform(238,256),rng.uniform(290,302),float(sys.argv[3]),310,rng.uniform(1.1,1.26),rng.uniform(-.4,.9)]
                else:
                    c=list(P[min(len(P)-1,int(rng.exponential(5)))][1])
                    for j,w in enumerate((3,2,0,0,.012,.15)):
                        if rng.rand()<.6: c[j]+=w*rng.randn()
                C.append(c)
            O=np.array(Q.map(one,[tuple(c)+(n,) for c in C for n in NS],chunksize=12)).reshape(len(C),G)
            P+=[(np.median(v)*.5+np.percentile(v,85)*.5,c,np.percentile(v,[10,25,50,75,90]).round()) for v,c in zip(O,C)]; P.sort(key=lambda t:-t[0])
    print(len(P)); [print(round(s),np.round(c,3).tolist(),*r) for s,c,*r in P[:5]]
    for lo in range(238,256,4):
        L=[x for x in P if lo<=x[1][0]<lo+4]
        if L: s,c,r=L[0]; print(lo,round(s),np.round(c,3).tolist(),r)
