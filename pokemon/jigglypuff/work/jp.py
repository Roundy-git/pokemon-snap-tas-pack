# planner that climbs towards the target (closest approach of the item)
from jt import *
import jt
def near(z,S,btn,targ,n=130):
    q=cpy(z)
    for u in S: co.step(q,*u)
    k=co.step(q,bits(btn),0,0)
    if k not in(0xA3,0xA2): return 9e9,None,q
    it=co.throw(q,k); B=9e9; blk=q.blk; t=q.t
    co.itstep(blk,it,())
    for i in range(1,n):
        if it.state!=1: break
        c=targ(t+i); ev=co.itstep(blk,it,(c,))
        if ev==4: return 0.,t+i,q
        d=math.dist(it.pos[:],c[:3]); B=min(B,d)
        if ev: break
    return B,None,q
def build(p,L,r):
    t1,a1,a2,g1,x,y,n1,g2,y2,n2=p; S=[(r,0,0)]*L; i=int(a1)
    if t1: 
        if i<L: S[i]=(r|t1,0,0)
        i+=17
    i+=int(g1)
    for j in range(max(0,i),min(L,i+int(n1))): S[j]=(r,int(x),int(y))
    i+=int(n1)+int(g2)
    for j in range(max(0,i),min(L,i+int(n2))): S[j]=(r,0,int(y2))
    return S
def plan(z,btn,targ,lo,hi,want=None,secs=6,rg=random,pre=None,r=0,turn=(0,1,2,8),fl=(25,75)):
    t0=time.time(); cd=max(z.thr,0); want=want or (lo+hi)//2; Bst=None; tries=0
    def ev(p,L):
        S=build(p,L,r); d,t,q=near(z,S,btn,targ); 
        if t is None: return -d,None,S
        if not lo<=t<=hi: return -abs(t-want)*4-5,None,S
        ok=sum(near(z,S2,btn,targ)[1] is not None for S2 in(S[:-1],S+[(r,0,0)]))
        return 50+ok*10-3*abs(t-want)-.03*(abs(p[6])+abs(p[9])),t,S
    cx=(17,45)
    while time.time()-t0<secs:
        new=lambda:([rg.choice(turn),rg.randrange(0,4),0,rg.randrange(0,6),rg.choice([-80,80,-70,70,0]),0,rg.randrange(0,40),rg.randrange(0,3),rg.choice([-80,80,-50,50]),rg.randrange(0,16)],max(cd+1,want-z.t-rg.randint(*fl)))
        c=None
        for _ in range(60):
            p,L=new(); 
            if L<2: continue
            e=ev(p,L); 
            if c is None or e[0]>c[0][0]: c=(e,p,L)
        if c is None: return None,0
        for it in range(260):
            if time.time()-t0>secs: break
            p=list(c[1]); L=c[2]
            for _ in range(rg.choice([1,1,2])):
                i=rg.choice([1,3,4,6,6,8,9,9,10,10,5])
                if i==10: L=max(cd+1,2,L+rg.choice([-4,-2,-1,1,2,4]))
                elif i in(4,8,5): p[i]=max(-80,min(80,p[i]+rg.choice([-30,-10,-3,3,10,30])))
                else: p[i]=max(0,p[i]+rg.choice([-5,-2,-1,1,2,5]))
            e=ev(p,L); tries+=1
            if e[0]>=c[0][0]: c=(e,p,L)
        if c[0][1] is not None and (Bst is None or c[0][0]>Bst[0]): Bst=(c[0][0],c[0][1],c[0][2])
        if Bst and Bst[0]>66 : break
        if Bst is None: plan.miss=min(getattr(plan,'miss',9e9),-c[0][0])
    return Bst,tries
jt.plan=plan
