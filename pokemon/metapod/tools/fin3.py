import sys
from fin2 import *
def pose_of(m):
    return [((1,(m.n[k]*.5)%40,m.y[k]) if m.s[k] in 'FR' else (0,(m.n[k]*.5)%38.5,m.y[k])) for k in range(4)]
def pre(S,t,n4=N4):
    """turn back from the throw at Metapod 4. t=(nf,h,r,..). returns (A,left,k)"""
    nf,h,r=t[:3]; Q=S.copy(); g=0
    while Q.m.s[3]!='F' and g<40: Q.step(R); g+=1
    if Q.m.s[3]!='F': return None
    left=g+n4-Q.m.n[3]; A=S.copy(); k=0
    def st(b=0):
        nonlocal k; A.step(b|(R if k<r else 0)); k+=1
    for _ in range(nf): st()
    for j in range(2):
        st(CR)
        while A.z.turn: st()
        for _ in range(h if j==0 else 1): st()
    return A,left-k,k
def jthrow(A,na,rf,x,y,left):
    """rf(i): buttons for the i-th step from here. throw after na steps, then run to the photo"""
    Q=A.copy()
    for i in range(na): Q.step(rf(i),*((x,y) if i<na-2 else (0,0)))
    c=Q.copy(); n0=len(Q.ev)
    if not Q.step(rf(na)|0x4000) or not Q.it: return 1e6,None
    it=Q.it[-1]; mn=1e9; v=it.vel; p=it.pos
    for i in range(left-na-1):
        if Q.it and mn>60:
            it=Q.it[-1]; p=it.pos; v=it.vel; l=math.sqrt(sum(a*a for a in v)) or 1; d=[Q.m.sph()[1][j]-p[j] for j in range(3)]; f=sum(d[j]*v[j] for j in range(3))/l
            if f>0: mn=min(mn,math.sqrt(max(0,sum(a*a for a in d)-f*f)))
        Q.step(rf(na+1+i))
    ev=[e[1] for e in Q.ev[n0:]]; bad=sum(e in('jump0','jump2','jump3') or e.startswith('hit') for e in ev)
    return mn+(0 if 'jump1' in ev else 300)+300*bad+(20 if bump(Q) else 0),Q
_mm={}
def total(H,hid,g,t,rng,n=20,wp=None,tr=6,xy=None):
    k=(hid,g)
    if k not in _mm:
        if len(_mm)>200: _mm.clear()
        _mm[k]=mid3(H,g)
    S=_mm[k]
    if S is None: return None
    q=pre(S,t)
    if not q: return None
    A,left,kk=q; na=left-t[3]-1
    if na<30 or bump(A): return None
    rf=lambda i: R if i+kk<t[2] else 0
    best=None
    for i in range(tr):
        if xy is None or best and best[0]>200: x,y=rng.randrange(20,73),rng.randrange(-40,5)
        else: x,y=xy if i==0 else (xy[0]+rng.randrange(-5,6),xy[1]+rng.randrange(-5,6)); x=max(-72,min(72,x)); y=max(-72,min(72,y))
        c,B=jthrow(A,na,rf,x,y,left)
        if best is None or c<best[0]: best=(c,B,(x,y)); xy=(x,y) if xy is None else xy
        if best[0]<60 and i>=1: break
    c,B,xy=best
    if B is None: return None
    d=abs(B.z.m-.8513)*1500+abs(B.z.cp-.82)*150
    if d>16 or c>66: return (-d-max(0,c-60)*.3,None,xy,round(B.z.m,4),round(B.z.cp,3),na)
    e=B.z.eye[:]; Q=pose_of(B.m); w=climb(e,Q,*(wp or (W0,P0)),n,rng)
    return (w[0],w[1:],xy,na,[round(v,1) for v in e],[(a,b,round(y,1)) for a,b,y in Q],B.m.n[1],B.log,left)
if __name__=='__main__':
    HS=[('full_4.p',0),('full_4.p',1),('full_1.p',0),('full_2.p',0),('full_3.p',0),('full_4.p',2),('full_2.p',1)]; H={h:head_of(*h) for h in HS}; out=[]
    try: st=[(o[4],o[5][1],o[5][2]) for o in pickle.load(open('reev.p','rb'))]
    except: st=[]
    if len(sys.argv)>3: st=[(o[1],o[2],o[3]) for o in pickle.load(open(sys.argv[3],'rb'))][:12]
    while time.time()-t0<LIM:
        hid,g,t=rng.choice(st)
        if len(sys.argv)<=3 and rng.random()<.7: hid=rng.choice(HS); g=(rng.randrange(0,60),rng.randrange(2),rng.randrange(0,70),0,rng.randrange(35,60),0); t=(0,rng.randrange(0,30),rng.randrange(0,150))
        t=(tuple(t)+(37,))[:4]; best=None
        if 0 and len(sys.argv)<=3: t=(0,t[1]//2,t[2]+20,37)
        for i in range(300):
            if time.time()-t0>LIM or i>25 and best is None or i>130 and best[0][0]<4600: break
            g2,t2=list(g),list(t)
            for _ in range(rng.choice([1,2,3])):
                if rng.random()<.4: k=rng.randrange(6); g2[k]=1-g2[k] if k in(1,3,5) else max(0 if k!=4 else 28,min(70,g2[k]+rng.choice([-20,-8,-3,-2,-1,1,2,3,8,20])))
                else: k=rng.randrange(4); t2[k]=max(0 if k<3 else 34,min([60,60,170,40][k],t2[k]+rng.choice([-20,-8,-3,-2,-1,1,2,3,8,20])))
            u=total(H[hid],hid,tuple(g2),tuple(t2),rng,20,best and best[0][1],6,best and best[0][2])
            if u and (best is None or u[0]>=best[0][0]): best=(u,tuple(g2),tuple(t2)); g,t=best[1:]
            elif best is None: g=tuple(g2); t=tuple(t2)
        if best: out.append((best[0][0],hid,best[1],best[2],best[0]))
    out.sort(key=lambda o:-o[0]); pickle.dump(out,open('f3_%d.p'%seed,'wb')); print(seed,len(out)); [print(o[:4],o[4][1:7]) for o in out[:4]]
