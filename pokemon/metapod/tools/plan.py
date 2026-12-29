from base import *
import random
co=course('river'); w0,j0=pickle.load(open('align.p','rb')); STOP=198
PX=[(-490.75,-82.24),(-112.43,-440.31),(-310.75,310.03),(-246.02,521.02)]; CX=[(-496.22,-81.25),(-117.97,-439.92),(-311.62,304.54),(-245.64,515.48)]; TOPS=[444.654,444.654,444.654,436.516]; RAD=64.8
def b3():
    z=co.start(w0+2)
    for _ in range(j0): co.step(z,0x10,0,0)
    z.vibph=z.vibph+STOP*1.5*math.pi/180; co_=z
    return z
class M:
    """heights: s in H F L R"""
    def __init__(s): s.s=['H']*4; s.n=[0]*4; s.y=list(TOPS)
    def cp(s): o=M(); o.s=list(s.s); o.n=list(s.n); o.y=list(s.y); return o
    def step(s):
        for k in range(4):
            s.n[k]+=1
            if s.s[k]=='F':
                s.y[k]-=2.97
                if s.y[k]<=2.13: s.s[k]='L'; s.n[k]=0
            elif s.s[k]=='R':
                s.y[k]+=9.9
                if s.y[k]>=TOPS[k]: s.s[k]='H'; s.n[k]=0
    def drop(s,k):
        if s.s[k]=='H': s.s[k]='F'; s.n[k]=0
    def jump(s,k):
        if s.s[k] in 'LF': s.s[k]='R'; s.n[k]=0
    def sph(s): return [(CX[k][0],s.y[k]+94.445,CX[k][1],RAD) for k in range(4)]
def itick(z,it,m):
    """one item step with the line rule and the hit; changes m. returns event"""
    sp=m.sph(); p=it.pos[:]; v=it.vel[:]; l=math.sqrt(sum(a*a for a in v)); st=it.state
    pre=[]
    if st==1 and l>0:
        for k in range(4):
            d=[sp[k][i]-p[i] for i in range(3)]; f=sum(d[i]*v[i] for i in range(3))/l
            if f>0 and sum(a*a for a in d)-f*f<=RAD*RAD: pre.append(k)
    ev=co.itstep(z.blk,it,sp)
    if st==1 and ev in(0,) or ev>=4:
        for k in pre: m.jump(k)
    if ev>=4 and it.kind==0xA2: m.drop(ev-4)
    return ev
def start():
    f='/srv/st/H0.z'
    if not os.path.exists(f): return b3()
    return cpy(_H0())
_c=[]
def _H0():
    if not _c:
        import ctypes; z=b3(); n,skip=pickle.load(open('/srv/st/H0.z','rb'))
        for i in range(n-skip): co.step(z,0x10,0,0)
        z.vibph+=(skip-1)*1.5*math.pi/180; _c.append(z)
    return _c[0]
class Sim:
    def __init__(s,z=None,m=None): s.z=z or start(); s.m=m or M(); s.it=[]; s.log=[]; s.t=0; s.ev=[]
    def copy(s): o=Sim(cpy(s.z),s.m.cp()); o.it=[cpy(i) for i in s.it]; o.log=list(s.log); o.t=s.t; o.ev=list(s.ev); return o
    def step(s,b,x=0,y=0):
        k=s.one(b,x,y); s.log.append((b,x,y)); return k
    def one(s,b,x=0,y=0):
        kd=co.step(s.z,b,x,y); s.t+=1; a=''.join(s.m.s); s.m.step()
        if kd in(0xA3,0xA2): s.it.append(co.throw(s.z,kd)); s.ev.append((s.t,'throw'))
        for i in s.it:
            q=list(s.m.s); e=itick(s.z,i,s.m)
            if e>0: s.ev.append((s.t,'hit%d'%(e-4) if e>=4 else 'surf%d'%e))
            for k in range(4):
                if q[k]!='R' and s.m.s[k]=='R': s.ev.append((s.t,'jump%d'%k))
        s.it=[i for i in s.it if i.state==1]; return kd
    def yaw(s): return view(s.z.eye[:],s.z.at[:])
CR,CL,CU,CD=1,2,8,4
def cturns(S,seq,b=0):
    for c in seq:
        S.step(b|c)
        while S.z.turn: S.step(b)
        S.step(b)
def aimthrow(S,k,seq,na,b=0,want='drop',rng=random,tries=70,settle=2):
    """turn, move the crosshair for na steps, throw a ball at Metapod k. returns (cost, Sim after the throw, stick)"""
    A=S.copy(); cturns(A,seq,b); best=None
    while A.z.thr>na: A.step(b)
    def ev(X,Y):
        Q=A.copy(); n0=len(Q.ev)
        for _ in range(na-settle): Q.step(b,X,Y)
        for _ in range(settle): Q.step(b)
        kd=Q.step(b|0x4000)
        if not kd: return 1e9,None
        if not Q.it: return 1e9,None
        R=Q.copy(); it=R.it[-1]; mn=1e9
        for _ in range(60):
            sp=R.m.sph()[k]; p=it.pos[:]; v=it.vel[:]; l=math.sqrt(sum(a*a for a in v)) or 1; d=[sp[i]-p[i] for i in range(3)]; f=sum(d[i]*v[i] for i in range(3))/l
            if want=='drop': mn=min(mn,math.dist(p,sp[:3]) if f<0 or f>l+65 else math.sqrt(max(0,sum(a*a for a in d)-f*f)))
            elif f>0: mn=min(mn,math.sqrt(max(0,sum(a*a for a in d)-f*f)))
            else: mn=min(mn,1000+abs(f))
            if not R.it: break
            R.step(0)
        new=[e for e in R.ev[n0:]]; bad=[e for e in new if e[1].startswith('jump') and not(want=='jump' and e[1]=='jump%d'%k) or e[1].startswith('hit') and want=="drop" and e[1]!='hit%d'%k]
        ok=any(e[1]==('hit%d' if want=='drop' else 'jump%d')%k for e in new)
        return mn+(0 if ok else 500)+300*len(bad),Q
    c=[(ev(0,0),0,0)]; X=Y=0
    for i in range(tries):
        if i<tries*.5: x,y=rng.uniform(-72,72),rng.uniform(-72,72)
        else: _,x,y=c[0]; g=16*(1-i/tries)+2; x+=rng.gauss(0,g); y+=rng.gauss(0,g)
        x=int(max(-72,min(72,x))); y=int(max(-72,min(72,y))); r=ev(x,y); c.append((r,x,y)); c.sort(key=lambda q:q[0][0])
    (v,Q),x,y=c[0]; return v,Q,(x,y)
