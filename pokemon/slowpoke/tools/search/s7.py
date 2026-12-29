from two import *
seed=int(sys.argv[1]);secs=float(sys.argv[2]);src=sys.argv[3].split(','); rng=np.random.default_rng(seed)
def mk2(q):
    p=mk(q[:8]); M=(5497.+(-2010-max(-2014,q[8]))*0,q[8]); h=ground(*M)[0]
    for i in(0,1): p=setf(p,0x28+24*i,M[0]-W2[0],h,M[1]-W2[2])
    a=int(q[9]>=.5); return p[:0x50]+struct.pack('>I',(79<<19)|(a<<13))+struct.pack('>f',q[10])+p[0x58:]
def V(z):
    if z['score']<3500: return z['score']*.5
    f_=lambda i:(1000*f(z['clr'][i]) if z['clr'][i]>=4 else 50*z['clr'][i])*min(1,z['clr'][i]/z['tot'][i]) if z['tot'][i]>0 else 0
    return 2400+2*f_(0)+f_(2)-(0 if z['clr'][2]>=4 else 300-40*z['clr'][2]-3*min(z['px'][2],15))
P=[]
for s in src:
    for p in pickle.load(open(s,'rb')):
        if p[2][5]<6250: P.append((p[0],V(dict(score=p[0],clr=p[3],px=p[4],tot=p[5])),np.r_[p[2],0,10.] if len(p[2])==9 else p[2],p[3],p[4],p[5]))
rng.shuffle(P) if False else None
P.sort(key=lambda a:-a[1]); P=P[:80]; S=np.array([.02,.05,.05,.04,8,200,200,1.,20,.6,20]); t=time.time(); g=0; T0=len(P)
while time.time()-t<secs:
    N=[]
    while len(N)<220:
        q=P[min(len(P)-1,int(rng.exponential(12)))][2].copy(); k=10**(-1.7*rng.random()); u=rng.random(11)<.35; q=q+S*k*rng.normal(size=11)*u; q[1]=min(1,max(0,q[1])); q[4]=min(39,max(0,q[4])); q[8]=min(-1918,max(-2014,q[8])); q[9]=min(1,max(0,q[9])); q[10]=min(74 if q[9]>=.5 else 39,max(0,q[10]))
        if rng.random()<.15: q[5]=rng.uniform(5300,6200);q[6]=rng.uniform(-5400,-4000)
        if inR(RA,q[5],q[6]): N.append(q)
    r=prun([mk2(q) for q in N],n=1); P+=[(z['score'],V(z),q,z['clr'][:3],z['px'][:3],z['tot'][:3]) for q,z in zip(N,r)]; P.sort(key=lambda a:-a[1]); P=P[:80]; g+=1
pickle.dump(P,open('/tmp/w/s7_%d.p'%seed,'wb')); print(seed,T0,g)
for s,v,q,c,px,tt in sorted(P,key=lambda a:-a[0])[:1]+P[:2]: E=eye(q[0],q[1]);print(s,round(v),c,px,tt,q.round(3).tolist(),'dist',round(math.hypot(E[0]-5497,E[2]-q[8])))
