import sys
from fin3 import *
Zb=0x2000
def tailz(P,n,p,rb=0):
    """P: Sim just after the throw, n steps to the photo step. p=(a,x1,y1,x2,y2,k): crosshair (x1,y1) for a steps, zoom from step a+1, zoomed stick (x2,y2) for k steps"""
    a,x1,y1,x2,y2,k=p; Q=P.copy()
    for i in range(n):
        if i<a: Q.step(rb,x1,y1)
        else: Q.step(rb|Zb,*((x2,y2) if i-a<k else (0,0)))
    return Q
def scoreq(Q): w,p=Q.yaw(); return sc(Q.z.eye[:],w,p,pose_of(Q.m))
def aimend(P,n,want,rng,N=300,secs=20):
    T=time.time(); best=None
    def f(p):
        Q=tailz(P,n,p); w,q=Q.yaw(); d=math.hypot(wr(w-want[0]),q-want[1]); return (scoreq(Q) if d<.09 else 0)-d*(300 if d<.09 else 3000),p,Q
    for i in range(N):
        if time.time()-T>secs: break
        if i<80: p=(rng.randrange(8,n-12),rng.randrange(-72,73),rng.randrange(-72,73),0,0,0)
        else:
            p=list(best[1])
            for _ in range(rng.choice([1,1,2])):
                j=rng.choice([0,1,2,1,2,3,4,5]); p[j]+=rng.choice([-9,-3,-1,1,3,9]) if j else rng.choice([-2,-1,1,2])
            p[0]=max(4,min(n-10,p[0])); p[5]=max(0,min(20,p[5])); p=[p[0]]+[max(-72,min(72,v)) for v in p[1:5]]+[p[5]]; p=tuple(p)
        r=f(p)
        if best is None or r[0]>=best[0]: best=r
    return best
if __name__=='__main__':
    A=pickle.load(open(sys.argv[3],'rb')); out=[]
    for a in A[seed-1::4]:
        if time.time()-t0>LIM: break
        log,u=a[4][7],a[4]; th=max(i for i,x in enumerate(log) if x[0]&0x4000); P=replay(log[:th+1]); n=len(log)-th-1
        b=aimend(P,n,u[1],rng,400,18); v=scoreq(b[2]); out.append((v,a[0],b[1],b[2].log,a)); print(seed,v,'free',a[0],b[1],[round(x,3) for x in b[2].yaw()],'want',[round(x,3) for x in u[1]],[round(x,1) for x in b[2].z.eye[:]],b[2].m.n,[round(y,1) for y in b[2].m.y],flush=True)
    pickle.dump(out,open('az_%d.p'%seed,'wb'))
