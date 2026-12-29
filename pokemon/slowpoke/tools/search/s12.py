from two import *
import glob
seed=int(sys.argv[1]);secs=float(sys.argv[2]);bmax=float(sys.argv[3]);src=sys.argv[4:]; rng=np.random.default_rng(seed)
_L=pickle.load(open('/srv/bz/s/rail0.p','rb'));_m=np.array([q[0] for q in _L]);_T=np.array([q[1] for q in _L]);_u=np.r_[True,np.diff(_m)>1e-7];_m,_T=_m[_u],_T[_u]
railbob=lambda m:15.03*math.sin(2*math.pi*np.interp(m,_m,_T)/240-.036)
# q: m lat yaw pit tM x z ry zM a1 t1 bob
def mk2(q):
    p=mk(q[:8]); d=q[11]-railbob(q[0]); y0,y1=struct.unpack('>f',p[12:16])[0],struct.unpack('>f',p[24:28])[0]; p=setf(p,12,y0+d); p=setf(p,24,y1+d)
    M=(5497.,q[8]); h=ground(*M)[0]
    for i in(0,1): p=setf(p,0x28+24*i,M[0]-W2[0],h,M[1]-W2[2])
    a=int(min(4,max(0,q[9]))); return p[:0x50]+struct.pack('>I',(79<<19)|(a<<13))+struct.pack('>f',q[10])+p[0x58:]
def V(z):
    if z['score']<3500: return z['score']*.5
    f_=lambda i:(1000*f(z['clr'][i]) if z['clr'][i]>=4 else 50*z['clr'][i])*min(1,z['clr'][i]/z['tot'][i]) if z['tot'][i]>0 else 0
    return 2400+2*f_(0)+f_(2)-(0 if z['clr'][2]>=4 else 300-40*z['clr'][2]-3*min(z['px'][2],15))
TR=[eye(m,l)[[0,2]] for m in np.arange(1.9,2.62,.03) for l in(0.,.5)]
RMAX=float(__import__("os").environ["RMAX"])
reach=lambda x,z:min(math.hypot(x-a,z-b) for a,b in TR)<=RMAX
LIM=[(2.6,2.76),(0,1),None,None,(0,36),None,None,None,(-2014,-1918),(0,4.99),(0,39),(-bmax,bmax)]
def clip(q):
    for i,l in enumerate(LIM):
        if l: q[i]=min(l[1],max(l[0],q[i]))
    return q
S=np.array([.02,.05,.05,.04,8,200,200,1.,20,1.5,15,8]); t=time.time(); g=0
if __name__=='__main__':
    P=[]
    for s in src:
        for g_ in glob.glob(s):
            for p in pickle.load(open(g_,'rb')): P.append((0,p[1],clip(np.r_[p[2],railbob(p[2][0])] if len(p[2])==11 else p[2]),0,0,0))
    P.sort(key=lambda a:-a[1]); P=[p for p in P if reach(p[2][5],p[2][6])][:120]; N=[p[2] for p in P]; P=[]
    while time.time()-t<secs:
        while len(N)<220 and P:
            q=P[min(len(P)-1,int(rng.exponential(14)))][2].copy(); k=10**(-1.7*rng.random()); u=rng.random(12)<.35; q=q+S*k*rng.normal(size=12)*u
            r=rng.random()
            if r<.12: q[5]=rng.uniform(5400,6300);q[6]=rng.uniform(-5600,-4000)
            elif r<.2: q[5]+=rng.normal()*60; q[2]+=rng.normal()*.03; q[0]+=rng.normal()*.005
            clip(q)
            if inR(RA,q[5],q[6]) and reach(q[5],q[6]): N.append(q)
        r=prun([mk2(q) for q in N],n=1); P+=[(z['score'],V(z),q,z['clr'][:3],z['px'][:3],z['tot'][:3]) for q,z in zip(N,r)]; P.sort(key=lambda a:-a[1]); P=P[:80]; g+=1; N=[]
    pickle.dump(P,open('/tmp/w/s12_%d.p'%seed,'wb')); print(seed,'gens',g)
    for s,v,q,c,px,tt in sorted(P,key=lambda a:-a[0])[:1]+P[:2]: E=eye(q[0],q[1]);print(s,round(v),c,px,tt,q.round(3).tolist(),'dist',round(math.hypot(E[0]-5497,E[2]-q[8])))
