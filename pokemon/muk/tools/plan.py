from ctl import *
class Planner:
    """R with the C press of a turn -> 4 draws on each of the next 16 steps. choose which turns get R."""
    def __init__(p,c,W=40,H=11,lam=4,wt=None): p.c=c; p.W=W; p.H=H; p.lam=lam; p.cw={}; p.cv={}; p.amb={}; p.wt=wt or {}
    def walk(p,b,pose,ch):
        k=(b,pose,ch)
        if k not in p.cw: n,v=p.c.w[b].walk(pose,ch); p.cw[k]=(n,(float(v[0]),float(v[1]),float(v[2])))
        return p.cw[k]
    def v(p,b,pose):
        k=(b,pose)
        if k not in p.cv: p.cv[k]=p.c.w[b].val(pose)
        return p.cv[k]
    def cur(p,b):
        """(decision tick, pose at decision)"""
        c=p.c; s=c.st[b]; q=c.pose(b); T=c.T()
        if s[0]==0: return s[2]+72,tuple(map(float,q))
        n=max(1,T-s[2]+1); best=None; st=(float(s[3]),float(s[4]),float(s[5]))
        for ch in range(3):
            k,v=c.w[b].walk(st,ch,min(n,144)); d=math.hypot(v[0]-q[0],v[1]-q[1])
            if best is None or d<best[0]: best=(d,ch)
        k,v=p.walk(b,st,best[1]); return s[2]+k+(72 if k<144 else 0),v
    def after(p,b,t,pose,o):
        if o<0: return t+72,pose
        k,v=p.walk(b,pose,o); return t+k+(72 if k<144 else 0),v
    def score(p,ws): return sum(p.wt.get(b,1)*(t+p.v(b,q)) for b,(t,q) in ws.items())
    def plan(p):
        c=p.c; T0=c.T(); s=c.e.w(SEED); ws={b:p.cur(b) for b in c.w if b in c.st and c.st[b][0]<2}
        B=[(0,s,ws,0,())]
        for j in range(p.H):
            per=16+getattr(p,'free',0); t0=T0+per*j; N={}
            for _,s,ws,nr,act in B:
                for r in (0,1):
                    S=s; W=dict(ws); done=0; D=sorted((t,b) for b,(t,q) in W.items() if t<=t0+per)
                    while D:
                        t,b=D.pop(0); m=4*max(0,min(16,t-1-t0))*r
                        S=adv(S,m-done); done=m
                        o,S=outcome(S); W[b]=p.after(b,t,W[b][1],o)
                        if W[b][0]<=t0+per: D=sorted(D+[(W[b][0],b)])
                    S=adv(S,64*r-done); n=nr+r; k=(S,)
                    sc=p.score(W)+p.lam*n
                    if k not in N or N[k][0]>sc: N[k]=(sc,S,W,n,act+(r,))
            B=sorted(N.values(),key=lambda x:x[0])[:p.W]
        return B[0][4],B[0][0]
    def turn(p,r):
        c=p.c
        for i in range(c.stall): c.step('R' if r and i==0 else '')
def go(c,p,Tend,stop=None,every=300,t0=None,limit=150):
    t0=t0 or time.time(); nx=c.T()+every
    while c.T()<Tend and time.time()-t0<limit:
        while c.sn%c.stall: c.step()
        a,sc=p.plan(); p.turn(a[0])
        if stop and stop(c): break
        if c.T()>=nx: nx+=every; print(c.tag,'T',c.T(),'p%.4f'%c.p(),' '.join('%d:%s(%.0f,%.0f,%.2f)V%.0f'%(b,'iwX'[c.st[b][0]],*c.pose(b),p.v(b,p.cur(b)[1])) for b in c.w if b in c.st and c.st[b][0]<2),'%.0fs'%(time.time()-t0),flush=True)
