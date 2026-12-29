import sys; sys.path.insert(0,'/srv/bz/score')
from jo import *
from lib import record
_mm={}
def lt(P): return max(i for i,e in enumerate(P.ev) if e[1]=='throw')
def srq(s_,m,e,a):
    r=fast(s_,e,a,m); v=r.total
    if v<4500: return v,v
    c=sum(min(1,r.clr[k]/max(1,r.tot[k]))*(200+1.047*(r.clr[k]-4)) for k in range(4) if k!=r.idx)
    return v+.35*(c-1000)+.25*(r.clr[r.idx]-820),v
def pscene(Q):
    e=np.array(Q.z.eye[:],np.float32); q=pose_of(Q.m)
    s_,m=scene(tuple(int(round(float(v)/100)*100) for v in e),tuple((a,t) for a,t,y in q))
    for k in range(4): move(s_,m,k,(PM[k][0],q[k][2],PM[k][1]),PM[k][2])
    s_['_a'][0][...]=s_['mats']; return s_,m,e
def reach(H,hid,g,t,xy):
    """state right after the jump throw, steps left"""
    k=(hid,g)
    if k not in _mm:
        if len(_mm)>300: _mm.clear()
        _mm[k]=mid3(H[hid],g)
    S=_mm[k]
    if S is None: return None
    q=pre(S,t)
    if not q: return None
    A,left,kk=q; na=left-t[3]-1; n=t[3]
    if na<26 or bump(A) or t[2]>kk+na: return None       # R is up before the throw
    Q=A.copy()
    for i in range(na): Q.step(R if i+kk<t[2] else 0,*(xy if i<na-2 else (0,0)))
    if not Q.step(0x4000): return None
    if (len(Q.log)+n)%2: return None
    return Q,n
def endok(Q,n0):
    ev=[e[1] for e in Q.ev[n0:]]
    return 'jump1' in ev and not any(e in('jump0','jump2','jump3') or e.startswith('hit') for e in ev) and not bump(Q) and ''.join(Q.m.s)=='LRLF'
def bound(P,n,wp,rng,N=24):
    n0=lt(P); Q=tailz(P,n,(max(8,n-20),0,0,0,0,0))
    if not endok(Q,n0): 
        return None
    sm=pscene(Q); e=sm[2]; f=lambda w,p: srq(*sm,at_of(e,w,p)); b=(f(*wp),)+tuple(wp)
    for i in range(N):
        s=.012*(1-.8*i/N); w,p=b[1]+rng.gauss(0,s),b[2]+rng.gauss(0,s); v=f(w,p)
        if v[0]>=b[0][0]: b=(v,w,p)
    return b
def solve(P,n,want,rng,N=220):
    """stick and zoom that end at the wanted view; best exact pictures on the way"""
    n0=lt(P); best=None; S={}
    for i in range(N):
        if i<50: p=(rng.randrange(8,n-12),rng.randrange(-72,73),rng.randrange(-72,73),0,0,0)
        else:
            p=list(best[1])
            for _ in range(rng.choice([1,1,2])):
                j=rng.choice([0,1,2,1,2,3,4,5]); p[j]+=rng.choice([-9,-3,-1,1,3,9]) if j else rng.choice([-2,-1,1,2])
            p=tuple([max(6,min(n-10,p[0]))]+[max(-72,min(72,v)) for v in p[1:5]]+[max(0,min(20,p[5]))])
        Q=tailz(P,n,p); w,q=Q.yaw(); d=math.hypot(wr(w-want[0]),q-want[1])
        if d<.05: s_,m,e=pscene(Q); v=srq(s_,m,e,np.array(Q.z.at[:],np.float32)); sc_=v[0]-60*d
        else: v=(0,0); sc_=-d*3000
        if v[1]>=4840 and endok(Q,n0): S[tuple(round(a,3) for a in (w,q))]=(v[0],p,Q.log,v[1])
        if best is None or sc_>=best[0]: best=(sc_,p)
    return S
def vrec(l):
    Q=replay(l); e=np.array(Q.z.eye[:],np.float32); q=pose_of(Q.m); return record(3,3,e,np.array(Q.z.at[:],np.float32),[dict(id=11,anim=q[k][0],time=float(q[k][1]),pos=(PM[k][0],q[k][2],PM[k][1]),yaw=PM[k][2]) for k in range(4)])
if __name__=='__main__':
    from score import prun
    from lib import record
    HS=[('full_4.p',0),('full_4.p',1),('full_1.p',0),('full_2.p',0),('full_3.p',0),('full_4.p',2),('full_2.p',1)]; H={h:head_of(*h) for h in HS}; P=[]
    for f in sys.argv[3].split(','): P+=pickle.load(open(f,'rb'))
    np_=int(os.environ.get('NP','4')); by=[p for p in P if HS.index(p[1])%4==seed%4] if os.environ.get('BYH') else P; P=rng.sample(by,min(np_,len(by))) if os.environ.get('BYH') else by[(seed-1)%4::4][:np_]
    pool=[[(0,p[1],p[2],p[3],p[4],(W0,P0),0)] for p in P]; T={}; n=0; SV=LIM*.68
    while time.time()-t0<SV:
        c=rng.choice(pool); v,hid,g,t,xy,wp,_=c[0]; g2,t2,q2=list(g),list(t),list(xy); n+=1
        for _ in range(rng.choice([0,1,1,2,3]) if not v else rng.choice([1,1,2,3])):
            u=rng.random(); s=rng.choice([-12,-6,-3,-2,-1,1,2,3,6,12])
            if u<.3: j=rng.choice([0,2,4]); g2[j]=max(0,min(70,g2[j]+s))
            elif u<.75: j=rng.randrange(4); t2[j]=max(0 if j<3 else 34,min([60,60,170,40][j],t2[j]+s))
            else: j=rng.randrange(2); q2[j]=max(-72,min(72,q2[j]+s))
        r=reach(H,hid,tuple(g2),tuple(t2),tuple(q2))
        if not r: continue
        b=bound(*r,wp,rng)
        if not b: continue
        if b[0][0]>=v: c[0]=(b[0][0],hid,tuple(g2),tuple(t2),tuple(q2),b[1:],b[0][1])
        if b[0][1]>=4850: T[(hid,tuple(g2),tuple(t2),tuple(q2))]=(b[0][0],b[1:],b[0][1])
    K=sorted(T.items(),key=lambda k:-k[1][1*0]-k[1][2]); print(seed,'outer',n,len(K),[(round(k[1][0]),k[1][2]) for k in K[:5]],[round(c[0][0]) for c in pool],flush=True); pickle.dump(([c[0] for c in pool],K[:200]),open('jpk_%d.p'%seed,'wb')); C=[]
    for k,v in K:
        if time.time()-t0>LIM*.93: break
        P_,n_=reach(H,*k); S=solve(P_,n_,v[1],rng); C+=[(x[0],)+k+(x[1],x[2],x[3]) for x in sorted(S.values(),key=lambda x:-x[0]-x[3])[:3]]
    C.sort(key=lambda p:-p[0]-p[-1]); C=C[:45]; G=prun([vrec(p[6]) for p in C],n=1) if C else []
    W=sorted([(g['score'],p,g['clr'][:4],g['tot'][:4]) for g,p in zip(G,C)],key=lambda w:-w[0]); pickle.dump(W,open('jp_%d.p'%seed,'wb')); print(seed,round(time.time()-t0),[(w[0],w[1][-1]) for w in W[:12]]); [print(w[0],w[1][1:6],w[2],w[3]) for w in W[:2]]
