import sys,math,pickle,time,struct,ctypes as ct,os
sys.path[:0]=['/srv/bb','/srv/pw/t','/srv/bb/s']
from rl import *
import numpy as np
W='/srv/bz/w/bb_'; Q='/srv/bb/st/'; os.makedirs(Q,exist_ok=True)
AN={0x80121410:'idle',0x80123320:'idl2',0x80124c20:'idl3',0x8011f9d0:'walk',0x80120850:'run',0x80125f00:'pest',0x80126680:'hit',0x80121a50:'lie',0x80125130:'getup',0x801283c0:'EAT'}
AI={k:i for i,k in enumerate(AN)}; AI={0x80121410:0,0x80123320:1,0x80124c20:2,0x8011f9d0:3,0x80120850:4,0x80125f00:5,0x80126680:6,0x80121a50:7,0x80125130:8,0x801283c0:9}
F=ct.CDLL('/srv/bb/fly.so'); _b=ct.create_string_buffer(open('/srv/bz/w/bbram.bin','rb').read(),0x800000)
_u=lambda a:struct.unpack('>I',_b.raw[a&0x7fffff:(a&0x7fffff)+4])[0]
F.init(_b,ct.c_uint32(_u(_u(0x800E6B30)+4))); dp=ct.POINTER(ct.c_double)
AA=lambda v:(ct.c_double*len(v))(*[float(x) for x in v])
def fly(p,v,ball=0,S=()):
    o=AA([0]*3); h=ct.c_int(); f=AA([0]*4); s=[x for q in S for x in q]; r=F.fly(AA(p),AA(v),o,ball,AA(s) if s else None,len(S),ct.byref(h),f); return r,list(o),h.value,list(f)
F.ground.restype=ct.c_double; F.ground.argtypes=[ct.c_double,ct.c_double,dp,ct.POINTER(ct.c_int)]
def ground(x,z): t=ct.c_int(); n=(ct.c_double*3)(); h=F.ground(x,z,n,ct.byref(t)); return h,t.value&0xffffff
TD=1870.
def vel(eye,yaw,pit,cv=(0,0,0)):
    d=[TD*math.cos(pit)*math.sin(yaw),TD*math.sin(pit)+100,TD*math.cos(pit)*math.cos(yaw)]; n=math.sqrt(sum(x*x for x in d)); return [50*d[i]/n+cv[i] for i in range(3)]
wr=lambda a:(a+math.pi)%(2*math.pi)-math.pi
def aim(e):
    O=off(e); t=[e.rf(0x80382C1C+4*i)+O[i] for i in range(3)]; E=cart(e)['eye']; d=[t[i]-E[i] for i in range(3)]; return E,math.atan2(d[0],d[2]),math.asin(d[1]/math.sqrt(sum(x*x for x in d)))
def view(e): c=cart(e); E,A=c['eye'],c['at']; return E,math.atan2(A[0]-E[0],A[2]-E[2]),math.asin(max(-1,min(1,(A[1]-E[1])/20)))
class P:
    def __init__(s,tag,secs=600): s.e=Biz('bb'+tag,secs=secs); s.e.step(); s.inp=[]; s.on=None; s.par=None
    def load(s,n):
        s.e.load(W+n+'.State'); s.e.c={}; s.par=n; s.inp=[]
    def save(s,n):
        s.e.save(W+n+'.State'); pickle.dump((s.inp,s.par),open(Q+n+'.p','wb'))
    def step(s,b='',x=0,y=0):
        s.e.step(b,int(round(x)),int(round(y))); s.inp.append((b,int(round(x)),int(round(y))))
        if s.on: s.on(s)
    @property
    def T(s): return s.e.w(0x80040CF4)
    def q(s): c=cart(s.e); return c['blk']+c['p'],c['lat']
    def mons(s): return sorted([q for q in pokes(s.e,(1,))],key=lambda q:s.key(q))
    def key(s,q): return q['o']
    def desc(s):
        E,y,p=view(s.e); q,l=s.q()
        return 'T%d q%.3f lat%.2f y%.2f p%.2f eye(%d,%d,%d) | '%(s.T,q,l,y,p,*E)+' '.join('%s@%.0f(%d,%d,%d y%.2f%s)'%(AN.get(m['anim'],hex(m['anim'])),m['at'],m['x'],m['y'],m['z'],m['yaw'],' H' if m['fl']&1 else '') for m in s.mons())+' it '+str([(i['id'],i['st'],[round(v) for v in i['p']]) for i in items(s.e)])
    def turn(s,yaw,pit,tol=.004,mx=200,cap=66,r=''):
        px=py=0; n=0
        while n<mx:
            E,y,p=aim(s.e); dy,d=wr(yaw-y),pit-p
            if abs(dy)<tol and abs(d)<tol: break
            x=max(-cap,min(cap,-dy*400)); v=max(-cap,min(cap,d*400)); x=max(px-12,min(px+12,x)); v=max(py-12,min(py+12,v)); px,py=x,v
            if abs(dy)>=tol and abs(x)<7: x=math.copysign(7,-dy)
            if abs(d)>=tol and abs(v)<7: v=math.copysign(7,d)
            s.step(r,x,v); n+=1
        return n
def solve(eye,tx,tz,cv=(0,0,0),S=(),ball=0,lo=-.6,hi=.75,first=False):
    R=[]; y0=math.atan2(tx-eye[0],tz-eye[2]); g=lambda y,p:fly(eye,vel(eye,y,p,cv),ball,S)
    def m(y,p):
        r,o,h,f=g(y,p)
        if h>=0 or r<=0: return 1e9,r
        k=f if first else o; return math.hypot(k[0]-tx,k[2]-tz),r
    for p in np.arange(lo,hi,.01): d,r=m(y0,p); R.append((d,y0,p,r))
    R.sort(); out=[]
    for k in R[:5]:
        if k[0]>1e8: continue
        b=k; st=.01
        while st>.0003:
            im=False
            for dy,dq in((st,0),(-st,0),(0,st),(0,-st)):
                d,r=m(b[1]+dy,b[2]+dq)
                if d<b[0]-1e-6: b=(d,b[1]+dy,b[2]+dq,r); im=True
            if not im: st/=2
        out.append(b)
    return sorted(out)
def hits(E,cv,c,r=70,lo=-.3,hi=.75,ball=1,others=()):
    """aims whose item hits sphere c, most central first"""
    out=[]; y0=math.atan2(c[0]-E[0],c[2]-E[2])
    for p in np.arange(lo,hi,.012):
        for dy in np.arange(-.16,.161,.01):
            rr,o,h,f=fly(E,vel(E,y0+dy,p,cv),ball,[(*c,r),*others])
            if h==0:
                d=math.hypot((o[0]-c[0])*math.cos(y0)-(o[2]-c[2])*math.sin(y0),0)
                out.append((round(d+rr*.2,1),rr,y0+dy,p))
    return sorted(out)
def cvel(g,n=2,r=''):
    E0=cart(g.e)['eye']; T0=g.T
    for _ in range(n): g.step(r)
    E1=cart(g.e)['eye']; return [(E1[i]-E0[i])/(g.T-T0) for i in range(3)]
def sph(g,skip=()):
    return [(m['x'],m['y']+44,m['z'],90) for m in g.mons() if not m['fl']&1]
def throw_to(g,tx,tz,btn='A',tol=.003,S=None,r='',hi=.7,verb=1,first=False,at=None,lo=-.35):
    e=g.e; b=None; la=30
    for it in range(12):
        cv=cvel(g,2,r); E=cart(e)['eye']; s=sph(g) if S is None else S; E=[E[i]+cv[i]*la for i in range(3)]
        b=solve(E,tx,tz,cv,s,ball=int(btn=='B'),lo=lo,hi=hi,first=first)
        if not b: print('nosol',tx,tz); return None
        _,ya,pa=aim(e); b.sort(key=lambda k:k[0]+20*max(abs(wr(k[1]-ya)),abs(k[2]-pa)))
        n=g.turn(b[0][1],b[0][2],tol=tol,r=r); la=min(n,20) if n>3 else 2
        if n<=3 and it and (at is None or g.T>=at-6): break
    T=g.T; g.step((btn+' '+r).strip())
    if verb: print('T',T,btn,'miss %.1f aim %.3f %.3f fl %d'%b[0],'it',it,'->',(round(tx),round(tz)),flush=True)
    return b[0]
def flick(g,b='C_Left'):
    g.step(b)
def ride(g,n,r='',pr=0):
    for i in range(n):
        g.step(r)
        if pr and i%pr==pr-1: print(g.desc(),flush=True)
def full(g):
    e=g.e; O=off(e); r=[]
    for m in g.mons():
        u=m['u']; r.append(dict(m,cp=[e.rf(u+0x1c+4*i)+O[i] for i in range(3)],cp2=[e.rf(u+0x28+4*i)+O[i] for i in range(3)],app=e.w(u+0x64),tg=e.w(u+0x70),w=e.rd(u,0x100)))
    return dict(T=g.T,q=g.q(),c=cart(e),m=r,it=items(e),v=view(e)[1:])
class CV:
    """running cart velocity"""
    def __init__(s): s.h=[]
    def up(s,g):
        s.h.append((g.T,cart(g.e)['eye'])); s.h=s.h[-5:]
        a,b=s.h[0],s.h[-1]; n=len(s.h)-1
        return [ (b[1][i]-a[1][i])/n if n else 0 for i in range(3)]
def trk(g,f,btn='A',tol=.005,cap=70,mx=260,at=None,r='',verb=1,ccur=True,okf=None,land=None):
    """track aim f(E,cv)->(yaw,pit) or None, fire when on target. counts inputs"""
    e=g.e; cv=CV(); cv.up(g); px=py=0; tgt=None; n=0; tv=[0,0]; tn=0; Iy=Ip=0.
    _,y,p=aim(e)
    E=cart(e)['eye']; q=f(E,[0,0,0])
    if q and ccur:
        d=wr(q[0]-y)
        while abs(d)>.75:
            g.step(('C_Left' if d>0 else 'C_Right')+(' '+r if r else '')); 
            for _ in range(18): g.step(r)
            _,y2,p=aim(e); n+=19
            if abs(wr(y2-y))<.3: print('Cfail',y,y2); break
            y=y2; d=wr(q[0]-y)
        cv=CV()
    while n<mx:
        v=cv.up(g); E=cart(e)['eye']; _,y,p=aim(e)
        if n%3==0 or tgt is None:
            E2=[E[i]+v[i] for i in range(3)]; t=f(E2,v)
            if t:
                if tgt is not None and n-tn<=4 and abs(wr(t[0]-tgt[0]))<.06 and abs(t[1]-tgt[1])<.05: tv=[.5*tv[0]+.5*wr(t[0]-tgt[0])/(n-tn),.5*tv[1]+.5*(t[1]-tgt[1])/(n-tn)]
                tgt=t; tn=n
        if tgt is None: g.step(r); n+=1; continue
        L_=n-tn+1; dy,dp_=wr(tgt[0]+tv[0]*L_-y),tgt[1]+tv[1]*L_-p
        tl=tol+max(0,n-70)*.0001
        if abs(dy)<.05 and abs(dp_)<.05: Iy=max(-.06,min(.06,Iy+dy)); Ip=max(-.06,min(.06,Ip+dp_))
        if abs(dy)<tl and abs(dp_)<tl and (at is None or g.T>=at) and (land is None or g.T+tgt[3]+1>=land) and len(cv.h)>4: break
        x=max(-cap,min(cap,-dy*400-Iy*120-tv[0]/.0003)); w=max(-cap,min(cap,dp_*400+Ip*120+tv[1]/.0003)); x=max(px-14,min(px+14,x)); w=max(py-14,min(py+14,w))
        if abs(dy)>=tol and abs(x)<7: x=math.copysign(7,-dy)
        if abs(dy)<tol*.7: x=-Iy*120-tv[0]/.0003; x=0 if abs(x)<7 else x
        if abs(dp_)>=tol and abs(w)<7: w=math.copysign(7,dp_)
        if abs(dp_)<tol*.7: w=Ip*120+tv[1]/.0003; w=0 if abs(w)<7 else w
        px,py=x,w; g.step(r,x,w); n+=1
    else:
        print('trk timeout',tgt,y,p); return None
    T=g.T; q0=g.q()[0]; g.step((btn+' '+r).strip(),px if abs(px)>=7 else 0,py if abs(py)>=7 else 0)
    if verb: print('T',T,'q%.3f'%q0,btn,'n',n,'aim %.3f %.3f'%tgt[:2],tgt[2:],flush=True)
    return T
def T_land(g,tx,tz,ball=0,lo=-.35,hi=.55,avoid=1):
    s=sph(g) if avoid else []
    def f(E,cv,mem={}):
        b=solve(E,tx,tz,cv,s,ball=ball,lo=lo,hi=hi)
        if not b: return None
        k=min(b,key=lambda k:k[0]*3+k[3]*.5); return (k[1],float(k[2]),round(k[0],1),k[3])
    return f
def T_hit(c,r=80,lo=-.3,hi=.75):
    def f(E,cv):
        b=hits(E,cv,c,r=r,lo=lo,hi=hi); 
        return (b[0][2],float(b[0][3]),b[0][0],b[0][1]) if b else None
    return f
def stall(g,until,r='',pr=0,k=[0],gap=17):
    """hold the cart with alternating C turns until until() is true (checked at every pair end)"""
    while not until():
        for b in('C_Left','C_Right'):
            g.step((b+' '+r).strip())
            for _ in range(gap): g.step(r)
        if pr: print(g.desc(),flush=True)
