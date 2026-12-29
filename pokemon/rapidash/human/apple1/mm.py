# mm.py seed secs types : layouts where a Rapidash may also be running, let go again, or shaking from a direct hit. order M,L,R
import sys,time,pickle,itertools
from fs import *
NP=[len(p) for p in PT]; A2,A3=rs2.A0[2],rs2.A0[3]
def st(i,t,K):
    """(idx,model,rear?) or None. t=(type,T,h,g)"""
    ty,T,h,g=t
    if i==1 and T<59: T=59
    if ty=='U': return K-3,A2+(K-1)%32,0
    if ty=='S': ph=K-T; return (T-4,A5+ph//2,1) if 6<=ph<=126 else None
    if ty=='X': n=K-T-128; return (T-3+n,A2+(n+1)%32,0) if n>=0 else None
    if ty=='D': ph=K-T-128-g; return (T-4+g,A5+ph//2,1) if 6<=ph<=126 else None
    if ty=='H': ph=K-h; return (T-4,A3+ph//2,0) if T+10<=h<=T+127 and 0<=ph<=126 else None
    if ty=='E': ph=K-h-128-g; return (T-4+g,A5+ph//2,1) if T+10<=h<=T+127 and 6<=ph<=126 else None
    if ty=='Y': n=K-h-128; return (T-3+n,A2+(n+1)%32,0) if T+10<=h<=T+127 and n>=0 else None
def val(c,n=7,pits=(-.05,-.015),full=False):
    tt,K,p,la,a=c
    if not(.0017*K<=p<=.0081*K+.005): return -9e3
    s=[st(i,tt[i],K) for i in range(3)]
    if None in s or not s[a][2]: return -9e3
    q=np.zeros(25); q[0]=(p-.005)/.005; q[1]=la; q[20]=q[24]=-1
    for i in range(3):
        if not 0<=s[i][0]<NP[i]: return -9e3
        q[5+4*i]=s[i][0]; q[8+4*i]=s[i][1]
    E=rs2.eye(q); be=[];ds=[]
    for i in range(3): P=PT[i][int(s[i][0])]; dx,dz=P[0]-E[0],P[2]-E[2]; be.append(math.atan2(dx,dz)); ds.append(math.hypot(dx,dz))
    if min(ds)<105 or ds[a]>800: return -9e3
    pz=math.atan2(PT[a][int(s[a][0])][1]+110-E[1],ds[a]); best=-9e3; w=math.asin(min(1,100/ds[a])); arg=None
    for j in range(n):
        y=be[a]+w*(2*j/(n-1)-1)
        if any(i!=a and abs((y-be[i]+math.pi)%(2*math.pi)-math.pi)*ds[i]<(52 if y>be[i] else 82) and abs((y-be[i]+math.pi)%(2*math.pi)-math.pi)<1 for i in range(3)): continue
        q[3]=y
        for dp in pits:
            q[4]=pz+dp; v=rs2.score(a,q)[0]
            if v>best: best=v; arg=(y,q[4])
    return (best,arg) if full else best
def rt(rng,ty,i,K):
    lo=59 if i==1 else 62; f=lambda a,b:int(rng.randint(a,b)) if b>a else a
    if ty=='U': return (ty,60,0,0)
    if ty=='S': return (ty,max(lo,K-f(8,126)),0,0)
    if ty=='X': return (ty,max(lo,K-128-f(0,120)),0,0)
    if ty=='D': g=f(1,25); return (ty,max(lo,K-128-g-f(8,126)),0,g)
    if ty=='H': h=K-f(0,126); return (ty,max(lo,h-f(10,127)),h,0)
    if ty=='E': g=f(1,25); h=K-128-g-f(8,126); return (ty,max(lo,h-f(10,127)),h,g)
    if ty=='Y': h=K-128-f(0,100); return (ty,max(lo,h-f(10,127)),h,0)
def mut(rng,t,k):
    ty,T,h,g=t; r=lambda s:int(round(s*k*rng.randn()))
    if rng.rand()<.5: T+=r(25)
    if rng.rand()<.4: h+=r(25)
    if rng.rand()<.3: g=max(1,g+r(8))
    return (ty,T,h,g)
def run(combo,rng,plo=.35,phi=1.9,N=260,n0=90,main=None):
    B=(-1e4,None)
    for _ in range(n0):
        K=rng.randint(75,400); a=int(rng.choice([i for i in range(3) if combo[i] in 'SDE'])) if main is None else main
        # place the cart close to the main one
        tt=[rt(rng,combo[i],i,K) for i in range(3)]; s=st(a,tt[a],K)
        if s is None or s[0]>=NP[a]: continue
        P=PT[a][int(max(0,s[0]))]; pp=np.arange(max(plo,.0017*K),min(phi,.0081*K),.02)
        if len(pp)==0: continue
        C_=rs2.C[np.clip((pp/.005).astype(int),0,len(rs2.C)-1)]; d=np.hypot(C_[:,0]-P[0],C_[:,2]-P[2]); g=np.where((d>200)&(d<650))[0]
        if len(g)==0: continue
        c=[tt,K,float(pp[rng.choice(g)]),rng.uniform(-.8,.8),a]; v=val(c,5,(-.03,))
        if v>B[0]: B=(v,c)
    if B[1] is None or B[0]<-8e3: return None
    C=B
    for n in range(N):
        tt,K,p,la,a=C[1]; k=10**(-1.5*rng.rand()); tt=list(tt)
        for i in range(3):
            if rng.rand()<.5: tt[i]=mut(rng,tt[i],k)
        if rng.rand()<.4: K+=int(round(25*k*rng.randn()))
        if rng.rand()<.2: s=int(round(20*k*rng.randn())); K+=s; tt=[(t[0],t[1]+s,t[2]+s,t[3]) for t in tt]
        if rng.rand()<.5: p+=.05*k*rng.randn()
        if rng.rand()<.4: la=float(np.clip(la+.5*k*rng.randn(),-.9,.95))
        tt=[(t[0],max(59,t[1]) if i==1 else max(60,t[1]),t[2],t[3]) for i,t in enumerate(tt)]
        c=[tt,K,p,la,a]; v=val(c,7 if n>N//2 else 5)
        if v>C[0] or rng.rand()<math.exp((v-C[0])/(80*(1-n/N)+1)): C=(v,c)
        if v>B[0]: B=(v,c)
    return B
def show(v,c): tt,K,p,la,a=c; return '%d K%d p%.3f la%.2f main %s | '%(v+50,K,p,la,'MLR'[a])+' '.join('%s:%s%s'%('MLR'[i],t[0],{'U':'','S':t[1],'X':t[1],'D':(t[1],t[3]),'H':t[1:3],'E':t[1:],'Y':t[1:3]}[t[0]]) for i,t in enumerate(tt))
if __name__=='__main__':
    sd,sec=int(sys.argv[1]),float(sys.argv[2]); CO=eval(sys.argv[3]); rng=np.random.RandomState(sd); T0=time.time(); H={}
    j=0
    while time.time()-T0<sec:
        co=CO[j%len(CO)]; j+=1; r=run(co,rng)
        if r: H.setdefault(co,[]).append(r)
    pickle.dump(H,open('mm_%d.p'%sd,'wb')); print(j,'runs'); A=[(max(h,key=lambda t:t[0]),len(h)) for h in H.values()]
    for (v,c),n in sorted(A,key=lambda t:-t[0][0])[:14]: print(n,show(v,c))
