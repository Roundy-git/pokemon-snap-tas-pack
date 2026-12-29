# bm.py state pool secs seed cap : beam over frozen layouts. node=(value,[acts],W3 bytes,(ts,mi,oy,op,at))
from raq import *
VL.vfr.restype=fl
def frz(w,a,mx=900): return VL.frz(co.c,C.byref(w),C.byref(Act(*a)),mx)
def lure(w,secs,seed,cap,base=(),mx=40):
    o=(fl*(9*(mx+1)))(); ow=(W3*mx)(); b=(Act*max(1,len(base)))(*[Act(*a) for a in base]); n=VL.lure(co.c,C.byref(w),C.c_double(secs),C.c_ulonglong(seed),fl(cap),len(base),b,o,ow,mx); return sorted([(o[9*j],int(o[9*j+1]),tuple(int(x) for x in o[9*j+2:9*j+9]),bytes(ow[j])) for j in range(n)],key=lambda q:-q[0]),o[9*mx]
ATS=(8.,)
def rolled(w,tmax,cap,dt=17):
    z=cpw(w); r=[]; t=0
    while t<=tmax and z.c.blk+z.c.m<=cap and z.near>12: r.append((t,cpw(z))); [wstep(z,0,0,0) for _ in range(dt)]; t+=dt
    return r
def nview(w,z,at=8.):
    y=cpw(w); y.c=z.c
    for v in y.v:
        if v.st>=EMG: v.an=9; v.at=at; v.yaw=0.
    return y
def aimq(y,o,cut=-1):
    s,m=scene(y); e,a,b=view(y,o); return fast(s,e,at_of(e,a,b),m,cut).total
OF=[(0,0),(.12,0),(-.12,0),(.12,-.05),(-.12,-.05),(0,-.05)]
def pv(w,cap,tmax=170,polish=0,rg=random):
    """real picture value of a frozen layout with everybody noticing"""
    best=(-1,None); R=rolled(w,tmax,cap)
    for t,z in R:
        y=nview(w,z); e=eye(y); L=sorted((math.hypot(v.x-e[0],v.z-e[2]),i) for i,v in enumerate(y.v) if v.st>=EMG)
        s,m=scene(y)
        for d,i in L[:2]:
            for a,b in OF[:3]:
                o=(a,b,i); e_,p,q=view(y,o); f=fast(s,e_,at_of(e_,p,q),m,best[0]).total
                if f>best[0]: best=(f,(t,)+o)
    if polish and best[1]:
        z=dict(R)[best[1][0]]; y=nview(w,z); s,m=scene(y)
        for k in range(polish):
            t,a,b,i=best[1]; g=.05 if k<polish/2 else .015; o=(a+rg.gauss(0,g),b+rg.gauss(0,g),i); e_,p,q=view(y,o); f=fast(s,e_,at_of(e_,p,q),m,best[0]).total
            if f>best[0]: best=(f,(t,)+o)
    return best
def root(name):
    w=ldb(open('st/%s.wb'%name,'rb').read()); w.nrand=0; w.near=1e9; w.step=0; z=cpw(w); assert frz(z,(0,0,0,0,0,0,0)); z.nrand=0; return z
if __name__=='__main__':
    st_,pool,secs,seed,cap=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]); rg=random.Random(seed*977+int(time.time())); os.makedirs(pool,exist_ok=True); r0=root(st_); t0=time.time(); k=0
    N=[(0,[],bytes(r0),None,'')]
    while time.time()-t0<secs-4:
        F=sorted(glob.glob(pool+'/*.p'),reverse=True); D={}
        for f in F:
            L=int(f.split('_')[-1][:-2]); D.setdefault(L,[]).append(f)
        u=rg.random(); node=N[0]
        if D and u>.12:
            L=rg.choice(sorted(D)); X=D[L]; f=X[min(len(X)-1,int(rg.expovariate(1/6.)))]
            try: node=pickle.load(open(f,'rb'))+(f,)
            except Exception: continue
        w=ldb(node[2]); base=[]
        if node[1] and rg.random()<.45: # redo the last throw around itself
            base=[node[1][-1]]; A=node[1][:-1]; w=cpw(r0); 
            if not all(frz(w,a) for a in A): continue
        else: A=node[1]
        if w.c.blk+w.c.m>cap-.004: continue
        X,ev=lure(w,3,rg.randrange(1<<40),cap,base); out=[]
        for v,ts,a,b in X[:14]:
            q=pv(ldb(b),cap); out.append((q[0],a,b,q[1]))
        out.sort(key=lambda q:-q[0]); 
        for q in out[:3]:
            f,o=pv(ldb(q[2]),cap,polish=40,rg=rg); k+=1
            if f>max(4800,node[0]-500): pickle.dump((f,A+[q[1]],q[2],o),open('%s/%05d_%d%d_%d.p'%(pool,f,seed,k,len(A)+1),'wb'))
