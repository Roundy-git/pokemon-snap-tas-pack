import sys; A=sys.argv[1:]; sys.argv=['x']; sys.path.insert(0,'/srv/sim')
from lu import *
seed=int(A[0]); secs=float(A[1]); r=np.random.default_rng(seed+100)
src=pickle.load(open(A[2],'rb'))        # list of (score,ap)
def mons(P): return [dict(id=132,anim=7 if q[5]==4 else 0,time=round(float(np.clip(round(float(q[3])*5)/5,56,67)),1) if q[5]==4 else 0.,pose=14 if q[5]==4 else 0,pos=(float(q[0]),1000.,float(q[1])),yaw=float(q[2])) for q in P]
CC={}
def shot(M,i,b,w,t,lim=0):
    eye=(float(E[i][0]),float(E[i][1]+b-1),float(E[i][2])); key=(tuple((q['anim'],q['time']) for q in M),tuple(int(round(x/100)) for x in eye))
    if key not in CC:
        if len(CC)>60: CC.clear()
        CC[key]=compose('cave',1,M,eye)
    s,m=CC[key]
    for k,q in enumerate(M): move(s,m,k,q['pos'],q['yaw'])
    def f(w,t): q=fast(s,eye,at_of(eye,w,t),m); return q.total+sum(min(q.clr[k],768)/768*q.clr[k]/max(1,q.tot[k]) for k in range(3))*9
    v=f(w,t)
    for d in (.03,.012,.005):
        while 1:
            z=max((f(w+a*d,t+c*d),w+a*d,t+c*d) for a,c in((1,0),(-1,0),(0,1),(0,-1)))
            if z[0]<=v: break
            v,w,t=z
        if v<lim-250: break
    return v,w,t
def full(ap,cam=None,j=None):
    lg,h=sim(ap,T=int(ap[-1][0])+460); 
    if h: return None
    c=proxy(lg) 
    if c[3]>30: return None
    return lg,c
def cold(ap):
    x=full(ap)
    if not x: return None
    lg,c=x; r=photo(lg,c[1],c[2],n=5,spread=4)
    if not r[0]: return None
    return dict(ap=ap,j=c[1],i=r[1],b=r[2],w=r[3],t=r[4],v=r[0])
t0=time.time(); res=[]; S=src[seed%4::4]
n=0
for v0,ap in S:
    if time.time()-t0>secs: break
    c=cold(sorted(ap)); 
    if not c: continue
    best=dict(c); T1=time.time(); D=float(A[3]) if len(A)>3 else 20.; k=0
    while time.time()-T1<D and time.time()-t0<secs+3:
        f=1-(time.time()-T1)/D; q=dict(c,ap=[tuple(x) for x in c['ap']]); u=r.random(); k+=1
        if u<.7:
            for _ in range(int(r.integers(1,3))):
                z=int(r.integers(len(q['ap']))); a,x,y=q['ap'][z]; s=r.choice([3,10,30]); q['ap'][z]=(max(0,a+(r.normal()*s/2 if r.random()<.6 else 0)),x+r.normal()*s,y+r.normal()*s)
            if any(not rch(x,y) for _,x,y in q['ap']) or any(b[0]-a[0]<46 for a,b in zip(q['ap'],q['ap'][1:])): continue
        if u>.4: q['i']=int(np.clip(q['i']+r.integers(-3,4),0,len(E)-1)); q['b']=float(np.clip(q['b']+r.normal()*12,0,78))
        if u>.85 or r.random()<.3: q['j']+=int(r.integers(-3,4))
        lg,h=sim(q['ap'],T=int(q['ap'][-1][0])+470)
        if h or not 0<q['j']<len(lg) or not feas(q['ap'],q['j'],float(E[q['i']][3])): continue
        P=lg[q['j']]
        if np.any(P[:,5]!=4) or np.any(np.abs(P[:,3]-61.5)>5): continue
        q['v'],q['w'],q['t']=shot(mons(P),q['i'],q['b'],q['w'],q['t'],c['v'])
        if q['v']>=c['v'] or r.random()<np.exp((q['v']-c['v'])/(40*f+2)):
            c=q
            if c['v']>best['v']: best=dict(c)
    lg,_=sim(best['ap'],T=best['j']+1); best['P']=lg[-1].copy(); res.append(best); n+=k
    print(seed,'from',round(v0),'->',round(best['v']),'p',round(float(E[best['i']][3]),3),'apples',len(best['ap']),k,flush=True)
pickle.dump(sorted(res,key=lambda q:-q['v']),open(f'hc_{seed}.p','wb'))
