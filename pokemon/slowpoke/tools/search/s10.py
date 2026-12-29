from two import *
seed=int(sys.argv[1]);secs=float(sys.argv[2]); rng=np.random.default_rng(seed)
# q: m,l,yaw,pit,tM,xM,zM,dfac, x1,z1,ry1,t1
def mk8(q):
    m,l,y,p,tM,xM,zM,df,x,z,ry,t=q; E=eye(m,l)-W2; h=ground(xM,zM)[0]; h1=ground(x,z)[0]; M=(xM-W2[0],zM-W2[2])
    r=setf(P0,8,*E,E[0]+20*math.cos(p)*math.sin(y),E[1]+20*math.sin(p),E[2]+20*math.cos(p)*math.cos(y))
    fy=math.atan2(E[0]-M[0],E[2]-M[1])+df
    return r[:0x20]+struct.pack('>I5f',79<<19,tM,M[0],h,M[1],fy)+struct.pack('>I5f',79<<19,t,x-W2[0],h1,z-W2[2],ry)+r[0x50:]
def V(z):
    if z['score']<3000: return z['score']*.5
    f_=lambda i:(1000*f(z['clr'][i]) if z['clr'][i]>=4 else 50*z['clr'][i])*min(1,z['clr'][i]/z['tot'][i]) if z['tot'][i]>0 else 0
    po=(z['score']-(f_(1) if z['clr'][1]>=4 else 0))/2-f_(0)
    return 2*po+2*f_(0)+f_(1)-(0 if z['clr'][1]>=4 else 300-40*z['clr'][1]-3*min(z['px'][1],15))
def okM(x,z): return inR(RB,x,z) and math.hypot(*(np.array((x,z))-E2))>478 and x>=5505 and z<-1545
def reach(x,z): return min(math.hypot(x-e[0],z-e[2]) for e in RL)<2100
RL=[eye(m,0) for m in np.arange(1.8,2.68,.04)]
def rnd():
    while 1:
        m=rng.uniform(2.4,2.75);l=.3*rng.random()**2; xM,zM=rng.uniform(5505,5800),rng.uniform(-2700,-2000); x,z=rng.uniform(5000,6100),rng.uniform(-5000,-3650)
        if not(okM(xM,zM) and inR(RA,x,z) and reach(x,z)): continue
        E=eye(m,l); a=math.atan2(xM-E[0],zM-E[2]); b=math.atan2(x-E[0],z-E[2]); g=(b-a+math.pi)%(2*math.pi)-math.pi
        if math.degrees(math.atan2(x-E[0],-(z-E[2])))<9.5 and abs(g)<.62 and 300<math.hypot(xM-E[0],zM-E[2])<520: return np.array([m,l,a+g*rng.uniform(.3,.7),rng.uniform(-.1,.1),rng.uniform(0,39),xM,zM,rng.normal()*.12,x,z,rng.uniform(0,6.3),rng.uniform(0,39)])
S=np.array([.02,.06,.05,.04,10,60,60,.1,150,150,1.,15]); t=time.time(); g=1; P=[p for i in(1,2,3,4) for p in pickle.load(open('/tmp/w/s9_%d.p'%i,'rb'))[:25]]; P.sort(key=lambda a:-a[1])
while time.time()-t<secs:
    N=[]
    while len(N)<250:
        if g==0: N.append(rnd()); continue
        q=P[min(len(P)-1,int(rng.exponential(10)))][2].copy(); k=10**(-1.7*rng.random()); u=rng.random(12)<.35; q=q+S*k*rng.normal(size=12)*u; q[1]=min(1,max(0,q[1])); q[4]=min(39,max(0,q[4])); q[11]=min(39,max(0,q[11]))
        if okM(q[5],q[6]) and inR(RA,q[8],q[9]) and reach(q[8],q[9]): N.append(q)
    r=prun([mk8(q) for q in N],n=1); P+=[(z['score'],V(z),q,z['clr'][:3],z['px'][:3],z['tot'][:3]) for q,z in zip(N,r)]; P.sort(key=lambda a:-a[1]); P=P[:60]; g+=1
pickle.dump(P,open('/tmp/w/s10_%d.p'%seed,'wb')); print(seed,g)
for s,v,q,c,px,tt in sorted(P,key=lambda a:-a[0])[:1]+P[:1]: E=eye(q[0],q[1]);print(s,round(v),c,px,tt,q.round(3).tolist(),'dist',round(math.hypot(E[0]-q[5],E[2]-q[6])))
