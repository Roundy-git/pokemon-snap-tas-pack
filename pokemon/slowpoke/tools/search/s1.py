from two import *
seed,secs=int(sys.argv[1]),float(sys.argv[2]); rng=np.random.default_rng(seed); E2=(5480,-1544.5); ys,xs=np.nonzero(RA); near=[(i*20,j*20-10500) for i,j in zip(xs,ys) if i*20<8000 and j*20-10500>-6500]
def rnd():
    while 1:
        m,l=rng.uniform(2.6,2.95),rng.random()**2; x,z=near[rng.integers(len(near))]; E=eye(m,l); a=math.atan2(E2[0]-E[0],E2[1]-E[2]); b=math.atan2(x-E[0],z-E[2]); d=(b-a+math.pi)%(2*math.pi)-math.pi
        if abs(d)<.62 and math.hypot(E2[0]-E[0],E2[1]-E[2])<650: return np.array([m,l,a+d*rng.uniform(0,.6),rng.uniform(-.2,.1),rng.uniform(5,38),x,z,rng.uniform(0,6.28)])
S=np.array([.03,.15,.08,.05,8,300,300,1.]); P=[]; t=time.time(); g=0
while time.time()-t<secs:
    N=[]
    while len(N)<400:
        if g==0: N.append(rnd()); continue
        q=P[min(len(P)-1,int(rng.exponential(10)))][2].copy(); k=10**(-1.7*rng.random()); u=rng.random(8)<.45; q=q+S*k*rng.normal(size=8)*u; q[1]=min(1,max(0,q[1])); q[4]=min(39,max(0,q[4]))
        if inR(RA,q[5],q[6]): N.append(q)
    r=prun([mk(q) for q in N],n=1); P+=[(z['score'],val(z),q,z['clr'][:3],z['tot'][:3]) for q,z in zip(N,r)]; P.sort(key=lambda a:-(a[0]*.3+a[1])); P=P[:60]; g+=1
pickle.dump(P,open('/tmp/w/s1_%d.p'%seed,'wb')); print(seed,g)
for s,v,q,c,tt in P[:3]: print(s,round(v),c,tt,q.round(3).tolist(),'dist',round(math.hypot(*(eye(q[0],q[1])[[0,2]]-E2))))
