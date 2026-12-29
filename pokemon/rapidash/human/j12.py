# record + safe variants, photo aim must hold for +-W yaw (human aim and the game's main switch)
import sys
A=sys.argv; sys.argv=['j8','1',A[2],'med']
from j8 import *
import j8
FULL=0; W=.009; MODE=A[3]; ST=float(A[2]); NS=np.random.RandomState(3).randn(24,8)
from d4 import sc3
def one(a):
    rs2.L.setshp(0.); rs2.L.setmind(0.); s1,sb,rel,i0,p,la,kpo,n=a; s1=int(round(s1+ST*1.2*n[0])); sb=int(round(sb+ST*1.2*n[1])); r=int(round(rel+ST*1.1*n[2])); i0=int(round(i0+ST*n[5])); kp=int(2*round((sb+kpo)/2)); pp=p+(kp-312)*.0017+ST*.0033*n[3]; l=la+.03*n[4]
    if MODE=='rec': s2=sb if sb>r else sb+21; x=(s1,sb,s2,min(i0+max(0,s2-r-1),90)); F=lambda m,dy,pi: sc(x,kp,pp,l,m,dy,pi)
    else: F=lambda m,dy,pi: sc3(s1,sb,(184,i0),kp,pp,l,m,dy,pi)
    C=[]
    for m in (0,1,2):
        v=[(F(m,dy,-.02),m,dy) for dy in np.arange(-.3,.301,.026)]
        for i in range(1,len(v)-1): C.append((min(v[i][0],max(v[i-1][0],v[i+1][0])),m,v[i][2]))
    C.sort(reverse=True); b=(-9,)
    for _,m,dy in C[:4]:
        for d in (-.012,0,.012):
            for pi in (-.03,-.01):
                q=(F(m,dy+d-W,pi),F(m,dy+d,pi),F(m,dy+d+W+(.022 if m==2 else 0),pi)); t=min(q[0],q[1],q[2]+(150 if m==2 and q[2]>0 else 0))
                if t>b[0]: b=(t,q[1],m)
    return (b[1] if b[0]>0 else 0) if not FULL else (b if b[0]>0 else (0,0,0))
if __name__=='__main__':
    T=time.time(); rng=np.random.RandomState(int(A[1])); P=[]; G=len(NS)
    f=lambda v:.5*np.median(v)+.5*np.percentile(v,85)
    with Pool(4) as Q:
        while time.time()-T<58:
            C=[]
            for _ in range(8):
                if len(P)<48 or rng.rand()<.15: sb=rng.uniform(290,303); c=[rng.uniform(242,258),sb,sb-rng.uniform(2,6),rng.uniform(57,63),rng.uniform(1.18,1.24),rng.uniform(-.2,.6),14]
                else:
                    c=list(P[min(len(P)-1,int(rng.exponential(4)))][1])
                    for j,w in enumerate((2,2,1.5,.5,.012,.12,1)):
                        if rng.rand()<.6: c[j]+=w*rng.randn()
                    c[6]=max(10,c[6]); c[3]=max(57,c[3])
                C.append(c)
            O=np.array(Q.map(one,[tuple(c)+(n,) for c in C for n in NS],chunksize=6)).reshape(len(C),G)
            P+=[(f(v),c,np.percentile(v,[10,25,50,75,90,100]).round()) for v,c in zip(O,C)]; P.sort(key=lambda t:-t[0])
    print(MODE,len(P)); [print(round(s),np.round(c,3).tolist(),*r) for s,c,*r in P[:6]]
