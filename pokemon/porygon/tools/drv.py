import math
CT=0x80382C1C; PV=0x80382CA0
def sv(n): e.save(S+n+'.st'); pickle.dump(e.log,open('/tmp/w/%s.log'%n,'wb'))
def ld(n): 
    e.load(S+n+'.st'); e.log=pickle.load(open('/tmp/w/%s.log'%n,'rb')); st.sx=st.sy=0
class St: sx=0; sy=0
st=St()
def info():
    b=e.w(0x80366BAC); idx=e.w(b); d=e.w(b+4); wp=[e.rf(d+4+4*i)*100 for i in range(3)]; c=e.w(0x80382C30)
    E=[e.rf(c+0x3c+4*i)+wp[i] for i in range(3)]; A=[e.rf(c+0x48+4*i)+wp[i] for i in range(3)]
    T=[e.rf(CT+4*i)+wp[i] for i in range(3)]; V=[e.rf(PV+4*i) for i in range(3)]; return idx,wp,E,A,T,V
def view(i=None):
    i=i or info(); d=[a-b for a,b in zip(i[3],i[2])]; n=math.dist(i[3],i[2]) or 1; return math.atan2(d[0],d[2]),math.asin(d[1]/n)
def pred(i=None,full=0):
    i=i or info(); E,T,V=i[2],i[4],i[5]; d=[T[0]-E[0],T[1]-E[1]+100,T[2]-E[2]]; n=math.hypot(*d); v=[50*a/n+b for a,b in zip(d,V)]; p=list(E)
    for k in range(300):
        v[1]-=.6
        for j in range(3): p[j]+=.5*v[j]
        if v[1]<0:
            g=ground(p[0],p[2])
            if g and p[1]<g[0]: return p,k,g[1]
    return p,k,0
def P():
    i=info(); idx,p,c=prog(e); return round(idx+p,4),round(c,3),[round(v) for v in i[2]],[round(v,3) for v in view(i)]
AN={0x80174d60:'hid1',0x80174b00:'hid23'}
def pk():
    wp=info()[1]; o=[]
    for r in pg.pokes(e,[137]): o.append((r['beh'],hex(r['hdr']) if 0 else hex(r['anim'])[-5:],[round(a+b) for a,b in zip(r['P'],wp)],round(r['Y'],2),round(r['t'],1)))
    return o
def items():
    o=e.w(0x8004A9E8+16); wp=info()[1]; r=[]
    while o>>24==0x80 and len(r)<10:
        r.append((e.w(e.w(o+0x58)) if e.w(o+0x58)>>24==0x80 else None,[round(a+b) for a,b in zip(pg.pos(e,e.w(o+0x48))[0],wp)])); o=e.w(o+4)
    return r
def stp(b='',x=0,y=0,sl=8):
    st.sx+=max(-sl,min(sl,x-st.sx)); st.sy+=max(-sl,min(sl,y-st.sy)); e.step(b,int(st.sx),int(st.sy))
def wr(a): return (a+math.pi)%(2*math.pi)-math.pi
def aimstep(tx,tz,b="",mx=78):
    "steer so that a throw would land on tx,tz; returns miss distance"
    i=info(); p,k,s=pred(i); E=i[2]
    ay=wr(math.atan2(tx-E[0],tz-E[2])-math.atan2(p[0]-E[0],p[2]-E[2])); dr=math.hypot(tx-E[0],tz-E[2])-math.hypot(p[0]-E[0],p[2]-E[2])
    miss=math.hypot(p[0]-tx,p[2]-tz)
    f=lambda q,dz: 0 if abs(q)<dz else math.copysign(max(9,min(mx,math.sqrt(40000*abs(q)))),q)
    x=-f(ay,.004); y=f(dr/2500,.004)
    stp(b,x,y); return miss,p,ay,dr
def run(n,b=''):
    for i in range(n): stp(b)
def tap(b): stp(b); stp(b); stp()
def aimfar(tx,tz,pt,b='',mx=75,gy=1500):
    i=info(); p,k,s=pred(i); E=i[2]; v=view(i)
    ay=wr(math.atan2(tx-E[0],tz-E[2])-math.atan2(p[0]-E[0],p[2]-E[2]))
    x=max(-mx,min(mx,-ay*gy)); y=max(-mx,min(mx,(pt-v[1])*500))
    if abs(x)<8: x=math.copysign(8,x) if abs(ay)>.003 else 0
    if abs(y)<8: y=math.copysign(8,y) if abs(pt-v[1])>.01 else 0
    stp(b,x,y); return p,ay,k,s
def bear(x,z): 
    E=info()[2]; return math.atan2(x-E[0],z-E[2])
def facing(tx,tz,mt=100):
    "C-turn toward the target, then settle"
    for j in range(4):
        a=wr(bear(tx,tz)-view()[0])
        if abs(a)<.8: return
        tap('C_Up' if 0 else ('C_Left' if a>0 else 'C_Right')); run(16)
def throw(tx,tz,it="B",tol=30,mt=110,ok=None,pr=1):
    "aim and throw; it=B ball / A apple"
    facing(tx,tz)
    for j in range(mt):
        m,p,ay,dr=aimstep(tx,tz)
        if m<tol and abs(st.sx)<35: break
    if pr: print('throw',it,j,P(),'miss',round(m),[round(v) for v in p],flush=True)
    stp(it); stp(it)
def show(): 
    q=pk(); print(e.w(0x80040CF4),P(),[(a,b,c) for a,b,c,_,_ in q],flush=True)
def nofacethrow(tx,tz,it='B',tol=30,mt=110):
    for j in range(mt):
        m,p,ay,dr=aimstep(tx,tz)
        if m<tol: break
    print('throw',it,j,P(),'miss',round(m),[round(v) for v in p],flush=True); stp(it); stp(it)
def stall(n,b='C_Right'):
    for j in range(n): stp(b if j%4<2 else '')

class CD: t=0
def tk(): return e.w(0x80040CF4)
def turns(b,n):
    for j in range(n): stp(b); stp(b); run(17)
def th(tx,tz,it='B',tol=30,mt=110,tol2=12):
    "aim; throw as soon as allowed and close enough"
    for j in range(mt):
        m,p,ay,dr=aimstep(tx,tz); w=46-(tk()-CD.t)
        if m<tol and w<=0: break
    print('throw',it,j,tk(),P(),'miss',round(m),[round(v) for v in p],hex((ground(p[0],p[2]) or (0,0))[1]),flush=True); stp(it); CD.t=tk(); stp(it)
def face(tx,tz):
    f=wr(bear(tx,tz)-view()[0]); n=int(round(f/(math.pi/2)))%4
    turns('C_Left',n) if n<3 else turns('C_Right',1)
def ap(tx,tz,it='A',tol=35): face(tx,tz); th(tx,tz,it,tol)
def st2(n,ev=1):
    for k in range(n): stall(19); (k%ev==ev-1) and (show(),print('    ',[(hex(a)[-2:] if a else a,b) for a,b in items()]))
def face(tx,tz):
    f=wr(bear(tx,tz)-view()[0]); 
    if abs(f)<1.0: return
    k=int(round(f/(math.pi/2)))%4
    turns('C_Left',k) if k<3 else turns('C_Right',1)
def face(tx,tz):
    for j in range(6):
        a0=view()[0]; stp(); 
        while abs(wr(view()[0]-a0))>.03 and abs(wr(view()[0]-a0))<3: a0=view()[0]; stp()
        f=wr(bear(tx,tz)-view()[0])
        if abs(f)<1.0: return
        turns('C_Left' if f>0 else 'C_Right',1)
from gmap import groundn
FAC={0x4c7f00:.2,0x996666:.2,0xb2997f:.2,0x7f4c00:.3,0x7f6633:.3,0xff7fb2:.3,0x331919:.3}
class LT: T=None
def sim(i):
    "full flight with bounces: first hit, rest position (None if lost)"
    E,T,V=i[2],i[4],i[5]; d=[T[0]-E[0],T[1]-E[1]+100,T[2]-E[2]]; n_=math.hypot(*d); v=[50*a/n_+b for a,b in zip(d,V)]; p=[a+b for a,b in zip(E,V)]; first=None
    for k in range(420):
        v[1]-=.6
        for j in range(3): p[j]+=.5*v[j]
        if v[1]>0 and not first: continue
        g=groundn(p[0],p[2])
        if not g: return first or p,None,k
        if p[1]<g[0]:
            if not first: first=[*p]
            f=FAC.get(g[1])
            if f is None: return first,None,k
            m_=math.hypot(*g[2]); q=[c/m_ for c in g[2]]
            if q[1]<0: q=[-c for c in q]
            sp=math.hypot(*v); u=[c/sp for c in v]; dt=-2*sum(a*b for a,b in zip(u,q)); u=[a+b*dt for a,b in zip(u,q)]; sp*=f; p[1]=g[0]+12
            if sp<13 and q[1]<.866: sp=13
            if sp<13: return first,p,k
            v=[c*sp for c in u]; p=[a+.5*b for a,b in zip(p,v)]
    return first,None,k
def lead(i):
    T=i[4]; 
    if LT.T and math.dist(LT.T,T)<60: T2=[2*a-b for a,b in zip(T,LT.T)]
    else: T2=T
    LT.T=T; return (*i[:4],T2,i[5])
def pred(i=None,full=0):
    i=i or info(); f,r,k=sim(i); return f,k,(ground(f[0],f[2]) or (0,0))[1]
def aimstep(tx,tz,b='',mx=78,rest=None):
    i=lead(info()); p,r,k=sim(i); E=i[2]
    ay=wr(math.atan2(tx-E[0],tz-E[2])-math.atan2(p[0]-E[0],p[2]-E[2])); dr=math.hypot(tx-E[0],tz-E[2])-math.hypot(p[0]-E[0],p[2]-E[2])
    miss=math.hypot(p[0]-tx,p[2]-tz); st.r=r
    f=lambda q,dz: 0 if abs(q)<dz else math.copysign(max(9,min(mx,math.sqrt(40000*abs(q)))),q)
    stp(b,-f(ay,.004),f(dr/2500,.004)); return miss,p,ay,dr
def th(tx,tz,it='A',tol=30,mt=110,rs=None,rtol=60):
    "aim; throw when allowed and close enough. rs: wanted rest spot"
    for j in range(mt):
        m,p,ay,dr=aimstep(tx,tz); w=46-(tk()-CD.t)
        ok=m<tol if rs is None else (st.r is not None and math.hypot(st.r[0]-rs[0],st.r[2]-rs[1])<rtol)
        if ok and w<=0: break
    print('throw',it,j,tk(),P(),'miss',round(m),[round(v) for v in p],'rest',st.r and [round(v) for v in st.r],flush=True); stp(it); CD.t=tk(); stp(it)
def ap(tx,tz,it='A',tol=35,**k): face(tx,tz); LT.T=None; th(tx,tz,it,tol,**k)
def sv(n): e.save(S+n+'.st'); pickle.dump(e.log,open('/tmp/w/%s.log'%n,'wb')); open('/tmp/w/%s.cd'%n,'w').write(str(CD.t))
def ld(n): 
    e.load(S+n+'.st'); e.log=pickle.load(open('/tmp/w/%s.log'%n,'rb')); st.sx=st.sy=0; LT.T=None
    try: CD.t=int(open('/tmp/w/%s.cd'%n).read())
    except Exception: CD.t=0
def who(k): return [q for q in pk() if q[0]==k][0]
def ball(k,over=35,tol=14,mt=90):
    q=who(k)[2]; face(q[0],q[2]); LT.T=None
    for j in range(mt):
        q=who(k)[2]; E=info()[2]; d=math.hypot(q[0]-E[0],q[2]-E[2]); tx=q[0]+(q[0]-E[0])/d*over; tz=q[2]+(q[2]-E[2])/d*over
        m,p,ay,dr=aimstep(tx,tz)
        if m<tol and tk()-CD.t>=46: break
    print('ball',k,j,tk(),P(),round(m),q); stp('B'); CD.t=tk(); stp('B')
def rfac():
    "turn until facing right of travel"
    for j in range(4):
        a=e.w(0x80382C04+0) if 0 else None
        break
def turns(b,n):
    for j in range(n): stp(b); run(16)
def settle():
    a0=view()[0]; stp()
    while abs(wr(view()[0]-a0))>.03: a0=view()[0]; stp()
def hold(n):
    "cheap wait: alternate C-left / C-right every input"
    for j in range(n): stp('C_Left' if j%2 else 'C_Right')
    settle()
def fdir(tx,tz):
    "turns needed from current view (settled) to have the target within ~1 rad"
    f=wr(bear(tx,tz)-view()[0]); return 0 if abs(f)<1.0 else (1 if f>0 else -1),f
def ap(tx,tz,it='A',tol=35,at=0,est=22,**k):
    "wait cheaply so the throw happens at tick>=at and 46 after the last one, then aim and throw"
    settle(); T=max(at,CD.t+46)
    left=T-tk(); s,f=fdir(tx,tz); 
    if left>150: hold(left-120)
    while True:
        s,f=fdir(tx,tz); left=T-tk()-est
        if s==0:
            if left>=12: turns('C_Left',1); turns('C_Right',1); continue
            break
        if left>=47: turns('C_Right' if s>0 else 'C_Left',3); settle() if 0 else None; continue
        turns('C_Left' if s>0 else 'C_Right',1)
    LT.T=None; c=CD.t; CD.t=max(c,T-46); th(tx,tz,it,tol,**k)
def ball(k,over=20,tol=14,mt=90,at=0):
    settle(); q=who(k)[2]; 
    while at-tk()>75: hold(min(100,at-tk()-60))
    while at-tk()>60: turns('C_Left',1); turns('C_Right',1)
    s,f=fdir(q[0],q[2])
    while s: turns('C_Left' if s>0 else 'C_Right',1); s,f=fdir(q[0],q[2])
    LT.T=None
    for j in range(mt):
        q=who(k)[2]; E=info()[2]; d=math.hypot(q[0]-E[0],q[2]-E[2]); tx=q[0]+(q[0]-E[0])/d*over; tz=q[2]+(q[2]-E[2])/d*over
        m,p,ay,dr=aimstep(tx,tz)
        if m<tol and tk()-CD.t>=46 and tk()>=at: break
    print('ball',k,j,tk(),P(),round(m),q); stp('B'); CD.t=tk(); stp('B')
def zaim(Y,PT,n,k=(300,500),mx=78,b='Z',pr=6):
    "hold Z and steer the view to yaw Y, pitch PT; zoomed stick is smooth"
    for j in range(n):
        i=info(); y,p=view(i); d=wr(Y-y); q=PT-p
        f=lambda v: max(-mx,min(mx,math.copysign(math.sqrt(40000*abs(v)),v)*1.0)) if abs(v)>.002 else 0
        stp(b,-f(d),f(q))
        if pr and j%pr==0: print(j,tk(),P()[0:2],[round(float(x),3) for x in view()],e.log[-1][1:])
