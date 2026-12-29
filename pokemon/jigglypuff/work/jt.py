# closed loop throws at a Jigglypuff / Koffing: plan in the simulator, ride in the game, plan again when the game lagged
from jg import *
import random
KIND={'A':0xA3,'B':0xA2}
def flight(z,it,blk,targ,t0,n=120):
    """tick of the hit after the item exists (it already stepped at t0)"""
    for k in range(1,n):
        if it.state!=1: return None
        ev=co.itstep(blk,it,(targ(t0+k),)); 
        if ev==4: return t0+k
        if ev: return None
    return None
def simthrow(z,seq,btn,targ,lo,hi):
    """seq: list of (bits,x,y); throw press comes after it"""
    q=cpy(z)
    for u in seq: co.step(q,*u)
    k=co.step(q,bits(btn),0,0)
    if k not in(0xA3,0xA2): return None
    it=co.throw(q,k); 
    if co.itstep(q.blk,it,(targ(q.t),))==4: return None
    return flight(q,it,q.blk,targ,q.t)
def rnd(rg,L,r=0,turn=(0,1,2,8)):
    """random way to spend L steps: view turn, waits and one or two stick pushes"""
    s=[(r,0,0)]*L; i=rg.choice([0,0,0,rg.randrange(max(1,L//2))])
    c=rg.choice(turn)
    if c and i<L: s[i]=(r|c,0,0); i+=17
    for _ in range(rg.choice([1,1,2])):
        i+=rg.choice([0,0,1,2,5,rg.randrange(1,20)]); n=rg.randrange(1,22); x=rg.choice([0,rg.randrange(-80,81)]); y=rg.choice([0,rg.randrange(-80,81),rg.randrange(-80,1)])
        for j in range(i,min(L-1,i+n)): s[j]=(r,x,y)
        i+=n
    return s
def plan(z,btn,targ,lo,hi,want=None,secs=6,rg=random,pre=None,r=0,turn=(0,1,2,8),fl=(25,75)):
    """best plan whose item hits between ticks lo and hi (simulator ticks)"""
    t0=time.time(); B=None; n=0
    cd=max(z.thr,0)
    while time.time()-t0<secs:
        h=rg.randint(lo,hi) if want is None else want+int(rg.gauss(0,3)); L=h-z.t-rg.randint(*fl)
        if L<max(2,cd+1): continue
        S=rnd(rg,L,r,turn); n+=1; t=simthrow(z,S,btn,targ,lo,hi)
        if t is None or not lo<=t<=hi: continue
        # sturdy? the same with the throw a step earlier or later and a slightly other target
        ok=1+sum(simthrow(z,S2,btn,targ,lo,hi) is not None for S2 in(S[:-1],S+[(0,0,0)]))
        c=(ok*10-(abs(t-want) if want else 0)-.02*sum(a!=b for a,b in zip(S,S[1:])),t,S)
        if B is None or c[0]>B[0]: B=c
    return B,n
def same(a,b): return a.t==b.t and abs(a.rx-b.rx)<=1 and abs(a.ay-b.ay)<.004 and abs(a.yaw-b.yaw)<.004 and abs(a.pitch-b.pitch)<.004 and a.di==b.di
def unbits(b): return ' '.join(n for n,v in BT.items() if v and b&v)
def ridethrow(g,btn,targ,lo,hi,want,secs=6,seed=0,r=0,turn=(0,1,2,8),note=None,fl=(25,75)):
    """ride a throw with replanning after lag; targ in simulator ticks. Returns predicted hit tick or None"""
    rg=random.Random(seed); P=plan(g.z,btn,targ,lo,hi,want,secs,rg,r=r,turn=turn,fl=fl)[0]
    if P is None: return None
    S=P[2]; i=0; nre=0
    while True:
        zz=cpy(g.z); 
        if i>=len(S):
            t=simthrow(g.z,[],btn,targ,lo,hi)
            if t is None or not lo<=t<=hi:
                P=plan(g.z,btn,targ,lo,hi,want,2,rg,r=r,turn=(0,),fl=fl)[0]; nre+=1
                if P is None or nre>8: return None
                S=P[2]; i=0; continue
            k=0
            while k<3:   # press until the game takes it
                n=g.step(btn+(' R' if r else ''),0,0) ; k+=1
                if n>=1: break
            g.step('R' if r else '')
            return t
        u=S[i]; co.step(zz,*u); n=g.step(unbits(u[0]),u[1],u[2])
        if n==0: continue        # the game did not step: same input again
        i+=n
        if n>1 or not same(zz,g.z):
            rest=S[i:]; t=simthrow(g.z,rest,btn,targ,lo,hi)
            if t is None or not lo<=t<=hi:
                P=plan(g.z,btn,targ,lo,hi,want,1.5,rg,r=r,turn=(0,),fl=fl)[0]; nre+=1
                if P is None or nre>12: return None
                S=P[2]; i=0
            else: S=rest; i=0
def watch(g,obj,frm,upto,inp=lambda k:('',0,0)):
    """step until object obj has animation frm; returns tick of the change"""
    k=0; pr=[m[2] for m in g.jm() if m[1]==obj]; pr=pr and pr[0]
    while k<upto:
        g.step(*inp(k)); k+=1
        for m in g.jm():
            if m[1]==obj:
                if m[2]==frm and pr!=frm and m[3]<4: return g.T()
                pr=m[2]
    return None
def stall(g,T,every=18,first=None):
    """hold the cart with view turns until game tick T"""
    k=0; d=first or 'C_Left'; o={'C_Left':'C_Right','C_Right':'C_Left'}; last=-99
    while g.T()<T:
        if g.z.turn==0 and g.z.t-last>=every: n=g.step(d); last=g.z.t; d=o[d]
        else: g.step()
