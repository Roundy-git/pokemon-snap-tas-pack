# wide robust search: any stop spots, best photo aim and moment assumed; objective = percentile under throw noise
import sys
A=sys.argv; sys.argv=['x','1','1','med']
from rob import *
ST=float(A[2]); OBJ=A[3]; NS=np.random.RandomState(3).randn(28,8)
def bestaim(x,kps,pf,la):
    b=(-9,)
    def F(kp,m,dy,pi):
        p=pf(kp); rs2.L.setcen(1,9 if m==1 else 1); v=sc(x,kp,p,la,m,dy,pi)+(46 if m==1 else 15)
        return v
    for kp in kps:
        for m in (0,1,2):
            for dy in np.arange(-.3,.301,.03):
                v=F(kp,m,dy,-.02)
                if v>b[0] and F(kp,m,dy+(-.012 if m==1 else .02),-.02)>0: b=(v,kp,m,dy,-.02)
    s=.02; g=np.random.RandomState(0)
    for _ in range(12):
        c=(b[1],b[2],b[3]+s*(g.rand()*2-1),b[4]+s*(g.rand()*2-1)); v=F(*c)
        if v>b[0] and F(c[0],c[1],c[2]+(-.012 if c[1]==1 else .02),c[3])>0: b=(v,*c)
        s*=.88
    return b
def one(a):
    rs2.L.setshp(0.); rs2.L.setmind(0.); rs2.L.setcen(2,9); s1,s3,i2,p,la,kp0,n=a
    x=(int(round(s1+ST*n[0])),int(round(s3+ST*n[1])),int(round(s3)),int(round(i2+ST*n[2])))
    if x[3]<57: return 4200.
    k=2*int(round(kp0/2)); kps=(k-4,k+2); kps=[q for q in kps if q>=max(x[1],0)+8] or [2*((x[1]+9)//2)]
    return bestaim(x,kps,lambda kp:p+(kp-kp0)*.0016+ST*.002*n[3],la+.03*n[4])[0]
if __name__=='__main__':
    T=time.time(); rng=np.random.RandomState(int(A[1])); P=[]; C0=[[249.9,295.4,59.5,1.234,-.05,313.6],[251,297,60,1.24,0,315],[252,298,60.5,1.245,.05,316],[250,296,59,1.234,.07,313.6],[253,299,61,1.25,0,317],[247,296,58,1.2175,.01,314],[249,296,57,1.2303,.194,316],[246,295,58,1.21,.2,310],[244,295,59,1.211,.387,310],[245,295,59,1.214,.42,312],[244,295.5,59.5,1.216,.45,312],[246,295,58.7,1.211,.387,308]]; G=len(NS); f=lambda v: .3*np.median(v)+1000*np.mean(1/(1+np.exp((5680-v)/20)))
    with Pool(2) as Q:
        while time.time()-T<float(A[4]):
            C=[]
            if not P: C=[list(c) for c in C0]
            for _ in range(8 if P else 0):
                if len(P)>0 and rng.rand()<.15: s3=rng.uniform(292,306); c=[rng.uniform(244,262),s3,rng.uniform(58,64),rng.uniform(1.2,1.3),rng.uniform(-.5,.4),s3+rng.uniform(10,24)]
                else:
                    c=list(P[min(len(P)-1,int(rng.exponential(4)))][1])
                    for j,w in enumerate((4,4,3,.015,.15,3)):
                        if rng.rand()<.6: c[j]+=w*rng.randn()*rng.choice([.4,1])
                    c[2]=max(56,c[2]); c[0]=max(236,c[0]); c[5]=max(310,c[5]); c[4]=min(.65,max(-.6,c[4]))
                C.append(c)
            O=np.array(Q.map(one,[tuple(c)+(n,) for c in C for n in NS],chunksize=7)).reshape(len(C),G)
            P+=[(f(v),c,np.percentile(v,[10,25,50,75,90,100]).round(),round(100*np.mean(v>=5680))) for v,c in zip(O,C)]; P.sort(key=lambda t:-t[0])
    pickle.dump(P[:60],open('w7_%s_%s.p'%(A[1],OBJ),'wb')); print(len(P)); [print(round(s),np.round(c,3).tolist(),*r) for s,c,*r in P[:7]]
