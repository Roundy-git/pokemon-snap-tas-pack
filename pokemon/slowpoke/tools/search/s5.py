from two import *
# M free along stuck window or fixed E2. mode: 'stuck' or 'E2'; er erosion of S1 region; needs second >=4 px
mode=sys.argv[1]; seed=int(sys.argv[2]); secs=float(sys.argv[3]); er=int(sys.argv[4]); rng=np.random.default_rng(seed)
from scipy.ndimage import binary_erosion
yy,xx=np.ogrid[-er:er+1,-er:er+1]; R=binary_erosion(RA,xx**2+yy**2<=er*er) if er else RA
ys,xs=np.nonzero(R); XZ=np.stack([xs*20.,ys*20.-10500],1); XZ=XZ[(XZ[:,0]>5400)&(XZ[:,0]<6500)&(XZ[:,1]>-5400)&(XZ[:,1]<-4250)]; SR=lambda x,z:x>5000 and z<-4200
def mk2(q):
    p=mk(q[:8]); M=(5497.,q[8]) if mode=='stuck' else tuple(E2); h=ground(*M)[0]
    for i in(0,1): p=setf(p,0x28+24*i,M[0]-W2[0],h,M[1]-W2[2])
    return p
hw=math.radians(17)
def rnd():
    while 1:
        m=rng.uniform(2.65,2.73);l=.1*rng.random()**2; z=rng.uniform(-2014,-1918); M=(5497.,z) if mode=='stuck' else E2; E=eye(m,l); d=math.hypot(M[0]-E[0],M[1]-E[2]); 
        if not 420<d<560: continue
        a=math.atan2(M[0]-E[0],M[1]-E[2]); X=XZ[rng.integers(len(XZ))]; b=math.atan2(X[0]-E[0],X[1]-E[2]); g=(b-a+math.pi)%(2*math.pi)-math.pi
        if abs(g)>(.6 if mode=='stuck' else .62): continue
        return np.array([m,l,a+g*rng.uniform(.2,.6),rng.uniform(-.1,.12),rng.uniform(5,38),*X,rng.uniform(0,6.28),z])
def V(q,z):
    if z['clr'][2]>=1: return val(z)-(4-min(4,z['clr'][2]))*12
    return val(z)-250-30*max(0,geo(q)*57.3-15)-(0 if z['px'][2] else 30)
S=np.array([.02,.08,.05,.04,8,150,150,1.,20]); P=[]; t=time.time(); g=0
while time.time()-t<secs:
    N=[]
    while len(N)<220:
        if g==0: N.append(rnd()); continue
        q=P[min(len(P)-1,int(rng.exponential(8)))][2].copy(); k=10**(-1.7*rng.random()); u=rng.random(9)<.4; q=q+S*k*rng.normal(size=9)*u; q[1]=min(1,max(0,q[1])); q[4]=min(39,max(0,q[4])); q[8]=min(-1918,max(-2014,q[8]))
        if inR(R,q[5],q[6]) and SR(q[5],q[6]): N.append(q)
    r=prun([mk2(q) for q in N],n=1); P+=[(z['score'],V(q,z),q,z['clr'][:3],z['px'][:3],z['tot'][:3]) for q,z in zip(N,r)]; P.sort(key=lambda a:-(a[0]*.1+a[1])); P=P[:50]; g+=1
pickle.dump(P,open('/tmp/w/s5_%s%d.p'%(mode,seed),'wb'))
for s,v,q,c,px,tt in P[:3]: M=(5497,q[8]) if mode=='stuck' else E2; print(mode,er,s,round(v),c,px,tt,q.round(3).tolist(),'ang',round(geo(q)*57.3,1),'dist',round(math.hypot(eye(q[0],q[1])[0]-M[0],eye(q[0],q[1])[2]-M[1])))
