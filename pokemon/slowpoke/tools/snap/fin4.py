import sys; seed=int(sys.argv[1]); secs=float(sys.argv[2]); src=sys.argv[3]
from two import *
O=pickle.load(open('/srv/bz/s/'+src,'rb')); R={o[0]:o for o in O if o[3]}; Ts=sorted(R); rng=np.random.default_rng(seed)
def mkp(q):
    T,m,y,p,l=q; T=min(Ts,key=lambda t:abs(t-T)); o=R[T]; pd=o[3]; s=o[1]; m=s['m']; E0=np.array(struct.unpack('>3f',pd[8:20])); E=E0+(eye(m,l)-eye(s['m'],s['lat']))
    return setf(pd,8,*E,E[0]+20*math.cos(p)*math.sin(y),E[1]+20*math.sin(p),E[2]+20*math.cos(p)*math.cos(y))
def V(z):
    M=max(range(3),key=lambda i:z['clr'][i]); B=2 if M==0 and z['tot'][2] else (1 if M==0 else 0)
    if z['score']<3400: return z['score']*.5+min(z['clr'][B],50)
    g=lambda i:(1000*f(z['clr'][i]) if z['clr'][i]>=4 else 50*z['clr'][i])*min(1,z['clr'][i]/z['tot'][i]) if z['tot'][i]>0 else 0
    return 2400+2*g(M)+g(B)-(0 if z['clr'][B]>=4 else 300-40*z['clr'][B]-3*min(z['px'][B],15))
if __name__=='__main__':
    t=time.time(); S=np.array([4,0,.004,.01,0]); L=(0,0.0); P=[]; N=[np.array([rng.uniform(Ts[0],Ts[-1]),2.689+rng.normal()*.006,2.5965+rng.normal()*.004,-.022+rng.normal()*.01,0]) for _ in range(240)]
    if len(sys.argv)>4: N+=[p[2] for p in pickle.load(open(sys.argv[4],'rb'))]
    while time.time()-t<secs:
        while len(N)<60 and P:
            q=P[min(len(P)-1,int(rng.exponential(8)))][2].copy(); q=q+S*10**(-1.6*rng.random())*rng.normal(size=5)*(rng.random(5)<.5); q[4]=0; q[0]=min(Ts[-1],max(Ts[0],q[0])); N.append(q)
        r=prun([mkp(q) for q in N],n=1); P+=[(z['score'],V(z),q,z['clr'][:3],z['px'][:3],z['tot'][:3]) for q,z in zip(N,r)]; P.sort(key=lambda a:-(a[0]+a[1])); P=P[:60]; N=[]
    pickle.dump(P,open('/tmp/w/f4_%d.p'%seed,'wb')); [print(src,min(Ts,key=lambda t:abs(t-p[2][0])),p[0],round(p[1]),p[3:],p[2].round(4).tolist()) for p in P[:4]]
