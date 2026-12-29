import sys; sys.path.insert(0,'/srv/bz/score')
from aimz import *
YO=0
def det(Q):
    w,p=Q.yaw(); e=np.array(Q.z.eye[:],np.float32); e[1]-=YO; q=pose_of(Q.m)
    s_,m=scene(tuple(int(round(float(v)/100)*100) for v in e),tuple((a,t) for a,t,y in q))
    for k in range(4): move(s_,m,k,(PM[k][0],q[k][2],PM[k][1]),PM[k][2])
    s_['_a'][0][...]=s_['mats']; return fast(s_,e,np.array(Q.z.at[:],np.float32),m)
def sur(Q):
    r=det(Q); v=r.total
    if v<4500: return v,v
    c=sum(min(1,r.clr[k]/max(1,r.tot[k]))*(200+1.047*(r.clr[k]-4)) for k in range(4) if k!=r.idx)
    return v+.35*(c-1000)+.25*(r.clr[r.idx]-820),v
def cand(H,hid,g,t,xy,pz):
    k=(hid,g)
    if k not in _mm:
        if len(_mm)>300: _mm.clear()
        _mm[k]=mid3(H[hid],g)
    S=_mm[k]
    if S is None: return None
    q=pre(S,t)
    if not q: return None
    A,left,kk=q; na=left-t[3]-1
    if na<26 or bump(A): return None
    rf=lambda i: R if i+kk<t[2] else 0
    Q=A.copy()
    for i in range(na): Q.step(rf(i),*(xy if i<na-2 else (0,0)))
    n0=len(Q.ev)
    if not Q.step(rf(na)|0x4000): return None
    n=left-na-1; a,x1,y1,x2,y2,k=pz; a=min(a,n-10)
    for i in range(n):
        if i<a: Q.step(rf(na+1+i),x1,y1)
        else: Q.step(rf(na+1+i)|Zb,*((x2,y2) if i-a<k else (0,0)))
    ev=[e[1] for e in Q.ev[n0:]]
    if 'jump1' not in ev or any(e in('jump0','jump2','jump3') or e.startswith('hit') for e in ev) or bump(Q) or ''.join(Q.m.s)!='LRLF': return None
    if len(Q.log)%2: return None
    a,b=sur(Q); return a,Q,b
YO=float(os.environ.get('YO','0')); _RR=0; NP=int(os.environ.get('NP','28'))
if __name__=='__main__':
    from fin3 import _mm
    HS=[('full_4.p',0),('full_4.p',1),('full_1.p',0),('full_2.p',0),('full_3.p',0),('full_4.p',2),('full_2.p',1)]; H={h:head_of(*h) for h in HS}; P=[]
    if sys.argv[3]=='az':
        for i in range(1,5):
            for v,f,pz,l,a in pickle.load(open('az_%d.p'%i,'rb')): P.append((v-60*(len(l)%2),a[1],a[2],a[3],a[4][2],pz,l,v))
    else:
        for f in sys.argv[3].split(','): P+=pickle.load(open(f,'rb'))
    P.sort(key=lambda p:-p[0]); P=P[:NP] if not os.environ.get('RR') else P; P=P[(seed-1)%4::4] if len(P)>5 else P
    P=[(0,)+tuple(p[1:]) for p in P]; pool=[[p] for p in P]; C={}; n=0; top={}
    while time.time()-t0<LIM:
        c=rng.choice(pool); v,hid,g,t,xy,pz=c[0][:6]; g2,t2,q2,z2=list(g),list(t),list(xy),list(pz); n+=1
        for _ in range(rng.choice([1,1,2,3])):
            u=rng.random(); s=rng.choice([-12,-6,-3,-2,-1,1,2,3,6,12])
            if u<.15: j=rng.choice([0,2,4]); g2[j]=max(0,min(70,g2[j]+s)); 
            elif u<.4: j=rng.randrange(4); t2[j]=max(0 if j<3 else 34,min([60,60,170,40][j],t2[j]+s))
            elif u<.6: j=rng.randrange(2); q2[j]=max(-72,min(72,q2[j]+s))
            else: j=rng.randrange(6); z2[j]=max(-72 if 0<j<5 else 0,min(72,z2[j]+s))
        r=cand(H,hid,tuple(g2),tuple(t2),tuple(q2),tuple(z2))
        if r and r[2]>=4840: C[(hid,)+tuple(map(tuple,(g2,t2,q2,z2)))]=(r[0],hid,tuple(g2),tuple(t2),tuple(q2),tuple(z2),r[1].log,r[2])
        if r and r[0]>=v: c[0]=(r[0],hid,tuple(g2),tuple(t2),tuple(q2),tuple(z2),r[1].log,r[2])
    from score import prun
    from lib import record
    K=[]; sn=set()
    for p in sorted(C.values(),key=lambda p:-p[-1]*2-p[0]):
        kk=(p[1],p[2],p[3][:3],p[5][1]//2,p[5][2]//2)
        if kk not in sn: sn.add(kk); K.append(p)
    nb=int(os.environ.get('NB','60')); K=K[:nb]; print(seed,'cands',len(C),round(time.time()-t0),flush=True)
    V=[]
    for p in K:
        Q=replay(p[6]); e=np.array(Q.z.eye[:],np.float32); q=pose_of(Q.m); V.append(record(3,3,e,np.array(Q.z.at[:],np.float32),[dict(id=11,anim=q[k][0],time=float(q[k][1]),pos=(PM[k][0],q[k][2],PM[k][1]),yaw=PM[k][2]) for k in range(4)]))
    G=prun(V,n=1) if V else []; W=sorted([(g['score'],p,g['clr'][:4],g['tot'][:4]) for g,p in zip(G,K)],key=lambda w:-w[0]); pickle.dump(W,open('gs_%d.p'%seed,'wb')); print(seed,round(time.time()-t0),[(w[0],w[1][-1]) for w in W[:12]]); [print(w[0],w[1][1:6],w[2],w[3]) for w in W[:2]]
    P=sorted((c[0] for c in pool),key=lambda p:-p[0]); pickle.dump(P,open('jo_%d.p'%seed,'wb')); print(seed,n)
    for p in P[:3]: print(round(p[0],1),p[-1],p[1:6])
