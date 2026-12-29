from t33 import *
GA=[(118,5),(116,6),(113,9),(112,8),(114,12),(112,12),(110,12),(108,12),(110,14),(114,14),(118,8),(115,7),(116,9),(111,12),(118,3),(117,11)]
def an(a):
    seed,(g12,g23),secs=a; g=np.random.default_rng(seed); t0=time.time(); best=cur=None
    def face(k,x):
        e=np.array([x,-7090.8,19609.4]); S=(k+g23+g12,k+g23,k); return S,[float(np.arctan2(*(e-PT[i+1][S[i]])[[0,2]])) for i in range(3)]
    while time.time()-t0<secs:
        if cur is None: c=[196,11380.,[0.,.2,-.15]]
        else:
            c=[cur[1][0],cur[1][1],list(cur[1][2])]; u=g.random()
            if u<.2: c[0]=int(np.clip(c[0]+g.integers(-3,4),186,206)); c[1]=float(np.clip(c[1]+g.normal(0,12),11290,11480))
            elif u<.5: c[1]=float(np.clip(c[1]+g.normal(0,18),11290,11480))
            else: i=g.integers(3); c[2][i]=float(g.uniform(-3.14,3.14)) if g.random()<.15 else c[2][i]+float(g.normal(0,.15))
        S,f=face(c[0],c[1]); yw=[x+y for x,y in zip(f,c[2])]
        z=fine(S,yw,c[1],18,int(g.integers(1e6)),cur[0][1:] if cur and g.random()<.7 else None); T=25*(1-(time.time()-t0)/secs)+1
        if cur is None or z[0]>=cur[0][0] or g.random()<np.exp((z[0]-cur[0][0])/T): cur=(z,c)
        if best is None or z[0]>best[0][0]: best=(z,c)
    return best,(g12,g23)
if __name__=='__main__':
    with mp.get_context('fork').Pool(4) as p: R=p.map(an,[(1,g,18) for g in GA],1)
    pickle.dump(R,open('t45.p','wb'))
    for (z,c),g in sorted(R,key=lambda r:-r[0][0][0]): print(z[0],'gaps',g,'k3',c[0],'x',round(c[1]),'facing',[round(float(wr(v)),2) for v in c[2]],np.round(z[1:],3))
