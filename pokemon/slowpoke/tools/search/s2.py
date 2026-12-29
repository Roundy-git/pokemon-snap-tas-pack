from two import *
from scipy.ndimage import binary_erosion
seed,secs=int(sys.argv[1]),float(sys.argv[2]); er=int(sys.argv[3]); rng=np.random.default_rng(seed)
R=RA
if er: 
    yy,xx=np.ogrid[-er:er+1,-er:er+1]; R=binary_erosion(RA,xx**2+yy**2<=er*er)
ys,xs=np.nonzero(R); near=[(i*20,j*20-10500) for i,j in zip(xs,ys) if 5700<i*20<7100 and -4600<j*20-10500]; T=[a for a in near if a[1]>-3900 and a[0]>6000]; print(len(T),max(T,key=lambda a:a[1]))
def ang(q): return geo(q)*57.3
def V(q,z):
    v=val(z)
    if z['clr'][2]<4: v-=6*max(0,ang(q)-17)+(0 if z['px'][2] else 20)
    return v
def rnd():
    m=rng.uniform(2.73,2.84);l=.1*rng.random(); x,z=T[rng.integers(len(T))]; E=eye(m,l); a=math.atan2(E2[0]-E[0],E2[1]-E[2]); return np.array([m,l,a+rng.uniform(.05,.25),rng.uniform(-.1,.08),rng.uniform(5,38),x,z,rng.uniform(0,6.28)])
S=np.array([.02,.08,.05,.04,8,200,200,1.]); P=[]; t=time.time(); g=0
while time.time()-t<secs:
    N=[]
    while len(N)<250:
        if g==0: N.append(rnd()); continue
        q=P[min(len(P)-1,int(rng.exponential(8)))][2].copy(); k=10**(-1.7*rng.random()); u=rng.random(8)<.45; q=q+S*k*rng.normal(size=8)*u; q[1]=min(1,max(0,q[1])); q[4]=min(39,max(0,q[4]))
        if inR(R,q[5],q[6]): N.append(q)
    r=prun([mk(q) for q in N],n=1); P+=[(z['score'],V(q,z),q,z['clr'][:3],z['px'][:3],z['tot'][:3]) for q,z in zip(N,r)]; P.sort(key=lambda a:-(a[0]*.1+a[1])); P=P[:50]; g+=1
pickle.dump(P,open('/tmp/w/s2_%d.p'%seed,'wb')); print(seed,g)
B=[p for p in P if p[3][2]>=4]+P
for s,v,q,c,px,tt in B[:3]: print(s,round(v),c,px,tt,q.round(3).tolist(),'ang',round(ang(q),1),'dist',round(math.hypot(*(eye(q[0],q[1])[[0,2]]-E2))))
