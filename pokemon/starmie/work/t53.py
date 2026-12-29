import t33
from t33 import *
D2=[0.,0.]
_tm=tmx
def tm2(k): return round((_tm(k)+D2[0])%80,3)
def an(a):
    seed,G,secs,start=a; g=np.random.default_rng(seed); t0=time.time(); best=cur=None
    def ev(c,z0,n):
        k,x,dy,d2,gi=c; g12,g23=G[gi]; e=np.array([x,np.interp(x,RX,RY),np.interp(x,RX,RZ)]); S=(k+g23+g12,k+g23,k); f=[float(np.arctan2(*(e-PT[i+1][S[i]])[[0,2]])) for i in range(3)]; yw=[u+v for u,v in zip(f,dy)]
        ee=e-OFF6; tt=[_tm(S[0]),round((_tm(S[1])+d2)%80,3),_tm(S[2])]; (s,m),o=scene(ee,S,[(0,tt[i]) for i in range(3)],yw)
        C=[angles(ee,q) for q in centres(s)]; dd=wr(C[1][0]-C[0][0]); Z=[(fast(s,ee,at_of(ee,y,p),m).total,y,p) for y,p in [(C[0][0]+w*dd,C[0][1]+w*(C[1][1]-C[0][1])+v) for w in(.3,.5) for v in(-.03,.01)]+([z0] if z0 else [])]; z=max(Z)
        for i in range(n):
            y,p=np.array(z[1:])+g.normal(0,.014 if i<n/2 else .005,2); q=fast(s,ee,at_of(ee,y,p),m).total
            if q>z[0]: z=(q,y,p)
        return z
    while time.time()-t0<secs:
        if cur is None: c=start
        else:
            c=[cur[1][0],cur[1][1],list(cur[1][2]),cur[1][3],cur[1][4]]; u=g.random()
            if u<.12: c[0]=int(np.clip(c[0]+g.integers(-2,3),188,204))
            elif u<.35: c[1]=float(np.clip(c[1]+g.normal(0,12),11300,11470))
            elif u<.45: c[3]=float(g.choice([0,0,.8]))
            elif u<.52: c[4]=int(g.integers(len(G)))
            else: i=g.integers(3); c[2][i]=float(g.uniform(-3.14,3.14)) if g.random()<.1 else c[2][i]+float(g.normal(0,.1))
        z=ev(c,cur[0][1:] if cur else None,16); T=22*(1-(time.time()-t0)/secs)+1
        if cur is None or z[0]>=cur[0][0] or g.random()<np.exp((z[0]-cur[0][0])/T): cur=(z,c)
        if best is None or z[0]>best[0][0]: best=(z,c)
    z=ev(best[1],best[0][1:],300); return max(z,best[0]),best[1],G[best[1][4]]
if __name__=='__main__':
    G=[(118,5),(116,6),(115,7),(112,8),(118,4),(118,8),(113,9),(114,5),(114,8),(117,4),(117,7)]; J=[(s,G,62,[197,11388.,[d,.3,-.12],0.,s%4]) for s,d in ((0,0.),(1,3.),(2,-.4),(3,3.))]
    with mp.get_context('fork').Pool(4) as p: R=p.map(an,J,1)
    pickle.dump(R,open('t53.p','wb'))
    for z,c,g in sorted(R,key=lambda r:-r[0][0]): print(z[0],'gaps',g,'k3',c[0],'x',round(c[1]),'facing',[round(float(wr(v)),2) for v in c[2]],'swim',c[3],np.round(z[1:],3))
