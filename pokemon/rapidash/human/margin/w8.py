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
    # runner 2 is hit late and stays up through the photo: no run-on, last apple only stops runner 3
    rs2.L.setshp(0.); rs2.L.setmind(0.); s1,s3,i2,p,la,kp0,n=a
    i=int(round(i2+ST*n[2])); S3=int(round(s3+ST*n[1])); k=2*int(round(kp0/2)); mid=(k-126+i2+131)/2; h=int(round(mid+ST*n[5]))
    if i<55 or h>i+132: return 4200.
    kps=[q for q in (k-2,k,k+2) if q>=S3+8 and q<h+127] 
    if not kps: return 4200.
    x=(int(round(s1+ST*n[0])),S3,h,i)
    return bestaim(x,kps,lambda kp:p+(kp-kp0)*.0016+ST*.002*n[3],la+.03*n[4])[0]
if __name__=='__main__':
    T=time.time(); rng=np.random.RandomState(int(A[1])); P=[]; C0=[[249.9,295.4,57.4,1.234,-.05,308],[247,293,57,1.23,0,306],[250,296,59,1.234,.07,310],[244,290,57,1.22,0,306],[249,296,58,1.22,0,306],[252,298,59,1.24,0,310]]; G=len(NS); f=lambda v: .3*np.median(v)+1000*np.mean(1/(1+np.exp((5680-v)/20)))
    with Pool(2) as Q:
        while time.time()-T<float(A[4]):
            C=[]
            if not P: C=[list(c) for c in C0]
            for _ in range(8 if P else 0):
                if len(P)>0 and rng.rand()<.15: s3=rng.uniform(284,302); c=[rng.uniform(244,262),s3,rng.uniform(58,64),rng.uniform(1.2,1.3),rng.uniform(-.5,.4),s3+rng.uniform(9,18)]
                else:
                    c=list(P[min(len(P)-1,int(rng.exponential(4)))][1])
                    for j,w in enumerate((4,4,3,.015,.15,3)):
                        if rng.rand()<.6: c[j]+=w*rng.randn()*rng.choice([.4,1])
                    c[2]=max(55,c[2]); c[0]=max(236,c[0]); c[5]=min(312,max(304,c[5])); c[4]=min(.65,max(-.6,c[4]))
                C.append(c)
            O=np.array(Q.map(one,[tuple(c)+(n,) for c in C for n in NS],chunksize=7)).reshape(len(C),G)
            P+=[(f(v),c,np.percentile(v,[10,25,50,75,90,100]).round(),round(100*np.mean(v>=5680))) for v,c in zip(O,C)]; P.sort(key=lambda t:-t[0])
    pickle.dump(P[:60],open('w8_%s_%s.p'%(A[1],OBJ),'wb')); print(len(P)); [print(round(s),np.round(c,3).tolist(),*r) for s,c,*r in P[:7]]
