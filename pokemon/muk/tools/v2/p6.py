from p4 import *
from f2n import F2N
def tab2(fn,ref,default):
    d=pickle.load(open(fn,'rb')); X=sorted({k[0] for k in d}); Z=sorted({k[1] for k in d}); M=np.full((len(Z),len(X)),np.nan)
    for (x,z),v in d.items(): M[Z.index(z),X.index(x)]=v-ref
    for _ in range(12):  # fill gaps from neighbours
        N=M.copy()
        for i in range(len(Z)):
            for j in range(len(X)):
                if np.isnan(M[i,j]):
                    a=[M[p,q] for p,q in((i-1,j),(i+1,j),(i,j-1),(i,j+1)) if 0<=p<len(Z) and 0<=q<len(X) and not np.isnan(M[p,q])]
                    if a: N[i,j]=sum(a)/len(a)
        M=N
    def f(x,z):
        fx=np.interp(x,X,range(len(X))); fz=np.interp(z,Z,range(len(Z))); a=min(int(fx),len(X)-2); b=min(int(fz),len(Z)-2); u,v=fx-a,fz-b; o=max(0,X[0]-x,x-X[-1])+max(0,Z[0]-z,z-Z[-1])
        return (1-u)*(1-v)*M[b,a]+u*(1-v)*M[b,a+1]+(1-u)*v*M[b+1,a]+u*v*M[b+1,a+1]-o*.35
    return f
F1=tab2('f1.p',4490,0); F2=tab2('f2.p',4490,0)
_X,_Z,_Y,_D=pickle.load(open('f3.p','rb')); _A=np.array([[[_D[(x,z,y)] for y in _Y] for x in _X] for z in _Z],'f8')-4480
def F3(x,z,y):
    fx=np.interp(x,_X,range(len(_X))); fz=np.interp(z,_Z,range(len(_Z))); a=min(int(fx),len(_X)-2); b=min(int(fz),len(_Z)-2); u,v=fx-a,fz-b; o=max(0,_X[0]-x,x-_X[-1]-30)+max(0,_Z[0]-z,z-_Z[-1]); t=(y%(2*math.pi))/(math.pi/6); c=int(t)%12; w=t-int(t)
    S=(1-w)*_A[:,:,c]+w*_A[:,:,(c+1)%12]
    return (1-u)*(1-v)*S[b,a]+u*(1-v)*S[b,a+1]+(1-u)*v*S[b+1,a]+u*v*S[b+1,a+1]-o*1.
FB={1:(560,2000,-1200,440),2:(650,2300,1100,1950),3:(-1000,20,2760,3700)}
class P5(P4):
    """finite horizon: maximise the photo score at tick Tend"""
    def __init__(p,c,W=1500,H=16,nmax=4,lamr=.02,lamn=.5,tmax=2400,skill=.55,wt=None):
        P3.__init__(p,c,wt=wt); P4.N+=1; import shutil; f='/tmp/m/fh_%d_%d.so'%(os.getpid(),P4.N); shutil.copy('/tmp/m/libfh.so',f); p.L=ct.CDLL(f); os.remove(f); L=p.L; fpp=ct.POINTER(ct.c_float); I=ct.c_int; ipp=ct.POINTER(I)
        L.ini(b'/tmp/m/ram.bin'); L.build.argtypes=[I,I,dd,dd,I,I,dd,I,I,dd,dd,I,I,fpp,dd,dd]; L.plan.argtypes=[I,ipp,ipp,dpp,ipp,dpp,I,ct.c_uint32,I,I,I,dd,dd,dd,dpp,I,ipp,dpp,I,I]; L.walk.argtypes=[dpp,I,I,dd,dd]; L.uval.restype=dd; L.uval.argtypes=[I,I,dpp,dd]
        p.W,p.H,p.nmax,p.lamr,p.lamn,p.tmax,p.skill=W,H,nmax,lamr,lamn,tmax,skill; p.done=set(); p.ban=0; p.Tend={}; p.free=0; p.kk2=0; p.c.pend=0; p.best={}
    def ens(p,b,mk):
        if (b,mk) in p.done: return
        p.done.add((b,mk)); x0,x1,z0,z1=FB[b]; g=20. if b<3 else 15.; W,H=int((x1-x0)/g)+1,int((z1-z0)/g)+1; ny=36
        if b==2: A=np.array([[[F2N(x0+g*i,z0+g*j,k*2*math.pi/ny) for k in range(ny)] for i in range(W)] for j in range(H)],'f4')
        elif b<3: f=(F1,F2)[b-1]; A=np.array([[f(x0+g*i,z0+g*j) for i in range(W)] for j in range(H)],'f4'); A=np.repeat(A[:,:,None],ny,2)
        else: A=np.array([[[F3(x0+g*i,z0+g*j,k*2*math.pi/ny) for k in range(ny)] for i in range(W)] for j in range(H)],'f4')
        A=np.ascontiguousarray(A.astype('f4')); a=(300,189.,.01,60) if mk else (144,130.,.1,72)
        p.L.build(b-1,mk,x0,z0,W,H,g,ny,a[0],a[1],a[2],a[3],p.tmax//20,A.ctypes.data_as(ct.POINTER(ct.c_float)),p.skill,0.)
    def dittos(p):
        c=p.c; T=c.T(); tt=[]; ps=[]
        for o,q in c.DP.items():
            k,ts,st,at,lp=c.DS[o]; now=(q['x'],q['z'],q['yaw'])
            if k!=1: t=ts+(120,320,320,50)[k]; e=now
            else:
                n=max(1,T-ts+1); best=None
                for ch in range(3):
                    v=(dd*3)(*st); p.L.walk(v,ch,min(n,320),90.,.1); d=math.hypot(v[0]-now[0],v[1]-now[1])
                    if best is None or d<best[0]: best=(d,ch)
                v=(dd*3)(*st); w=p.L.walk(v,best[1],320,90.,.1); e=tuple(v); t=ts+w+(120 if w<320 else 0)
                if best[0]>25: t=T+int((80-at)/1.25)+64*(4-lp); e=now   # joined in the middle of a walk
            tt.append(max(T+1,int(t))); ps+=list(e)
        return tt,ps
    def plan(p):
        c=p.c; T0=c.T(); I=ct.c_int; bs=[1,2,3]; kind=[];tt=[];ps=[];te=[];wt=[]
        for b in bs:
            s=c.st.get(b); mk=c.mk.get(b,0); p.ens(b,mk); kind.append(mk); te.append(p.Tend[b]); q=c.pose(b)
            if s[0]>=2: t,v=T0+60,tuple(map(float,q))
            else: t,v=p.cur(b)
            if t>=te[-1] and s[0]==1:   # walking through the end: value where it will be then
                pass
            tt.append(max(T0+1,int(t))); ps+=list(v); wt.append(p.wt.get(b,1.) if te[-1]>T0 else 0.)
        p.dt,p.dp=p.dittos(); x=(dd*3)(); a=p.L.plan(3,(I*3)(*kind),(I*3)(*tt),(dd*9)(*ps),(I*3)(*te),(dd*3)(*wt),T0,c.e.w(SEED),p.W,p.H,p.nmax,p.lamr,p.lamn,0.,x,len(p.dt),(I*len(p.dt))(*p.dt),(dd*len(p.dp))(*p.dp),getattr(c,'pend',0),p.ban); p.best={b:round(x[i]) for i,b in enumerate(bs)}
        return (a,),sum(p.best.values())
def advance(p,tol=2.,maxtry=5,verbose=0):
    """one turn, checked in the real game: if the result is worse than predicted, go back and try another input"""
    c=p.c; p.ban=0; a=p.plan()[0][0]; S=c.save('ad%d'%(p.kk2%2)); p.kk2+=1; pe=c.pend; c0=[]; sc=lambda: sum(p.best[b]*p.wt.get(b,1.) for b in p.best)
    E0=sc(); ban=0
    for k in range(maxtry):
        p.turn(a); q=c.pend; p.ban=0; p.plan(); E1=sc(); c0.append((E1-.0*k,k,a))
        if E1>=E0-tol: break
        if k==maxtry-1: break
        if k==0: E0=E1 if 0 else E0
        ban|=1<<a; T1=c.save('ae%d'%(k)) if E1>=max(x[0] for x in c0) else None
        if T1: keep=(T1,q,E1,dict(p.best))
        c.load(S); c.pend=pe; p.ban=ban; a=p.plan()[0][0]; p.ban=0
    if E1<max(x[0] for x in c0): c.load(keep[0]); c.pend=keep[1]; p.best=keep[3]; E1=keep[2]
    p.tries=len(c0); return E1
def tight_turn(p,a):
    """one stall turn ending at the first step where the next C press is taken"""
    c=p.c; r,n=a&1,a>>1; T0=c.T(); w=c.e.w; D=0x80382BFC; d0=w(D); b='C_Right' if d0==0 else 'C_Left'
    for i in range(3): c.step((b+(' R' if r else '')) if c.T()-T0<2 else '',raw=True)
    if w(D)==d0:
        c.step(raw=True)
        if w(D)==d0: return False
    while c.T()<T0+13: c.step(raw=True)
    nb='C_Right' if w(D)==0 else 'C_Left'; d1=w(D); L=c.look; q=(c.sn,c.st)
    best=None; reg=0
    c.look=lambda:None
    try:
        for m in range(9):
            S=c.save('tt%d'%m); 
            for q in (0,1): c.step(nb,raw=True)
            for q in range(3): c.step(raw=True)
            v=c.p() if w(D)!=d1 else 9; c.load(S)
            if v<9: reg+=1
            if best is None or v<best[0]-1e-5: best=(v,S)
            if reg>=2: break
            c.step(raw=True)
    finally: c.look=L
    c.load(best[1])
    for i in range(n):
        t=c.T()
        while c.T()==t: c.step('R',raw=True)
    c.pend=int(bool(r or n)); return True
def info5(c,p): return 'T %d p%.4f '%(c.T(),c.p())+' '.join('%d%s:%s(%.0f,%.0f,%.2f)'%(b,'GM'[c.mk.get(b,0)],'iweh'[c.st[b][0]],*c.pose(b)) for b in (1,2,3))+' exp %s'%p.best
