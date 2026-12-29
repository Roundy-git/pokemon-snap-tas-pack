from plan import *
def items(e):
    o=e.w(0x8004A9F8); r=[]; 
    while o and len(r)<30:
        d=e.w(o+0x48); u=e.w(o+0x58)
        if u>>24==0x80 and d>>24==0x80: r.append((o,e.rd(u,4),[e.rf(d+0x1c+4*i+0) for i in range(3)],[e.rf(u+8+4*i) for i in range(3)]))
        o=e.w(o+4)
    return r
def view(e):
    k=e.w(0x80382C30); v=[e.rf(k+0x3c+4*i) for i in range(6)]; d=[v[i+3]-v[i] for i in range(3)]; n=math.sqrt(sum(x*x for x in d)) or 1
    return v[:3],math.atan2(d[0],d[2]),math.asin(max(-1,min(1,d[1]/n)))
def fly(p,v,tg,tmax=400):
    """closest approach of a free ball to tg (x,y,z) ; returns (dist, step, miss vector)"""
    p=list(p); v=list(v); b=(1e9,0,None); 
    for t in range(tmax):
        a=p[:]
        v[1]-=.6
        for k in range(3): p[k]+=v[k]*.5
        # segment closest point
        d=[p[k]-a[k] for k in range(3)]; q=[tg[k]-a[k] for k in range(3)]; f=max(0,min(1,sum(d[k]*q[k] for k in range(3))/(sum(x*x for x in d)+1e-9))); m=[a[k]+f*d[k]-tg[k] for k in range(3)]; D=math.sqrt(sum(x*x for x in m))
        if D<b[0]: b=(D,t+f,m)
        if p[1]<tg[1]-300: break
    return b
def ramp(n,sx,sy):
    """n frames of stick with soft start and end; mean value = (sx,sy)"""
    w=[min(1,(i+1)/6,(n-i)/6) for i in range(n)]; k=n/sum(w); return [(int(round(max(-80,min(80,sx*x*k)))),int(round(max(-80,min(80,sy*x*k))))) for x in w]
def throw(c,S,n,tg,q0=(0,0),btn='B',tol=45,maxit=14,pre=(),lead=None,verbose=1):
    """from save S: n frames of stick (sx,sy), then press btn. tunes until predicted miss<tol. tg(t)-> centre at arrival tick"""
    def ev(q):
        c.load(S)
        for b in pre: c.step(b,raw=True)
        old={i[0] for i in items(c.e)}
        for x,y in ramp(n,*q): c.step('',x,y,raw=True)
        c.step(btn,raw=True); c.step(btn,raw=True); T0=c.T(); it=None
        for i in range(14):
            nw=[i for i in items(c.e) if i[0] not in old]
            if nw and any(nw[0][3]): it=nw[0]; break
            c.step('',raw=True)
        if not it: return (9e9,0,(9e9,)*3),None,None
        T=c.T(); t=150
        for _ in range(3): r=fly(it[2],it[3],tg(T+t)); t=r[1]
        return r,T+t,it
    q=list(q0); best=None; H=[]
    def miss(r): # 2d miss: perpendicular in x,z plane at closest approach
        return np.array(r[2])
    J=None
    r,ta,it=ev(q); best=(r[0],tuple(q),ta); k=1
    if verbose: print('  thr',[round(v,1) for v in q],'miss %.0f'%r[0],[round(v) for v in r[2]],'arr T%.0f'%(ta or 0),flush=True)
    lam=1.; m0=miss(r)
    while best[0]>tol and k<maxit:
        if J is None:
            J=np.zeros((3,2))
            for a in range(2):
                qq=list(best[1]); h=8. if qq[a]<60 else -8.; qq[a]+=h; rr,_,_=ev(qq); k+=1; J[:,a]=(miss(rr)-m0)/h
        d,_,_,_=np.linalg.lstsq(J,-m0,rcond=None); d=np.clip(d*lam,-25,25); qq=[float(np.clip(best[1][a]+d[a],-76,76)) for a in range(2)]
        dd=np.array(qq)-np.array(best[1])
        if np.abs(dd).max()<.15: break
        r,ta,it=ev(qq); k+=1; m1=miss(r)
        if verbose: print('  thr',[round(v,1) for v in qq],'miss %.0f'%r[0],[round(v) for v in r[2]],'arr T%.0f'%(ta or 0),flush=True)
        J=J+np.outer(m1-m0-J@dd,dd)/(dd@dd)
        if r[0]<best[0]: best=(r[0],tuple(qq),ta); m0=m1; lam=1.
        else: lam=.6
    if tuple(best[1])!=tuple(q) or True: r,ta,it=ev(best[1])
    return best
