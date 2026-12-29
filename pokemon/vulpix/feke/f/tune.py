# exact-score fine tuning as a function
from rl2 import *
w=None; rg=random.Random(1)
def after(a):
    z=cpw(w)
    for x in a:
        if not AL.doact(co.c,C.byref(z),C.byref(Act(*x))): return None
    return z
VAL=lambda c,t:0. if c<4 or not t else min(1,c/t)*(200+800*(min(c,768)-4)/764)
def sm(r): return r.total if r else 0
wr_=lambda a:(a+math.pi)%(2*math.pi)-math.pi
def cam(z0,t,y,p):
    """steer the real camera from the last throw to the wanted view in t steps: best real picture"""
    B=(0,None,None)
    for n1 in (0,4,8):
        for K in (500,1400):
            z=cpw(z0); 
            for i in range(t):
                a=angles(z.c.eye[:],z.c.at[:]); ex=wr_(y-a[0]); ey=p-a[1]; left=t-i
                if i<1 or left<=2: u=(0 if i<1 else 0x2000,0,0)
                elif i<n1+1: u=(0,-80 if ex>.03 else 80 if ex<-.03 else 0,80 if ey>.03 else -80 if ey<-.03 else 0)
                else: u=(0x2000,int(max(-80,min(80,-K*ex))),int(max(-80,min(80,K*ey))))
                if i in(1,2): u=(u[0],u[1]*i//3,u[2]*i//3)
                wstep(z,*u)
            if z.nrand or z.c.blk!=3: continue
            s,m=scene(z); r=fast(s,z.c.eye[:],z.c.at[:],m)
            if r.total>B[0]: B=(r.total,r,z)
    return B
def en(a,bk,bt,j,floor=0,rk=0,rp=(-6,-4,-2,0,2,4,6),seed_=None):
    z=after(a); B=(0,); RB=[floor]
    if z is None: return B
    t=0; z00=cpw(z)
    for d in sorted(rp):
        if bt+d<22: continue
        run(z,[(0,bt+d-t,0,0)]); t=bt+d
        if z.nrand or z.c.blk!=3: continue
        F=max(0,int((max(floor,RB[0])-12)//10*10)); m_,mm=scene(z); e=eye(z)
        b=best_aim(m_,mm,e,floor=F) if seed_ is None else best_aim(m_,mm,e,floor=F,seeds=[seed_],grid=2.,ring=1,top=1,steps=(1.,.5,.25))
        if b[0]>=max(F,1):
            q0,r,zz=cam(z00,t,b[1],b[2])
            if not q0: continue
            r_i=b[0]; b=(q0,b[1],b[2]); V=[VAL(r.clr[q],r.tot[q]) for q in range(3)]; R_=2*V[r.idx]+2*r.posepts+sum(V)-V[r.idx] if r.idx>=0 and r.framed else q0*.5
            if R_>RB[0]: RB[0]=R_; B=(R_,0,t,(b[1],b[2]),bytes(zz),b[0])
    return B

def tune(b,acts,bt,secs,seed,T=0):
    global w,rg
    w=W3.from_buffer_copy(b); w.nrand=0; rg=random.Random(seed); t0=time.time(); acts=[tuple(x) for x in acts]
    b0=en(acts,0,bt,0)
    if not b0[0]: b0=en(acts,0,bt,0,0,0,range(-14,16,2))
    if not b0[0]: return (0,acts,bt,0)
    c=(b0[0],acts,b0[2],b0[3],b0[5]); best=c
    while time.time()-t0<secs:
        a=[list(x) for x in c[1]]
        if a:
            for _ in range(rg.choice([1,1,2])):
                x=a[rg.randrange(len(a))]; u=rg.random()
                if u<.7: s=rg.choice([1,2,4,8]); x[2]=max(-80,min(80,x[2]+round(rg.gauss(0,s)))); x[3]=max(-80,min(80,x[3]+round(rg.gauss(0,s))))
                elif u<.85: x[1]=max(8,min(75,x[1]+rg.choice([-1,1])))
                else: x[6]=max(0,x[6]+rg.choice([-2,-1,1,2]))
        a=[tuple(x) for x in a]
        if a==c[1]: 
            if a: continue
            break
        f=1-(time.time()-t0)/secs; b_=en(a,0,c[2],0,c[0]-(rg.expovariate(1/max(.01,T*f)) if T else 0),0,(-4,-2,0,2,4),c[3])
        if not b_[0]: continue
        if b_[0]>c[0]: b2=en(a,0,b_[2],0,b_[0],0,(-3,-1,0,1,3)); b_=b2 if b2[0]>b_[0] else b_
        c=(b_[0],a,b_[2],b_[3],b_[5])
        if c[0]>best[0]: best=c
    return (best[4],best[1],best[2],best[0])
