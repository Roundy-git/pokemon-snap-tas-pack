from t6 import *
GR=[(1,4),(4,8),(8,12),(12,19)]
def an_(a):
    seed,secs=a; g=np.random.default_rng(seed); t0=time.time(); cur=None; best=None
    while time.time()-t0<secs:
        if cur is None: c=dict(k=194,g23=GR[seed][0],g12=121-GR[seed][0],e=int(np.linalg.norm(E0-np.array([11400,-7089,19609]),axis=1).argmin()),dy=[0,.2,-.3],a=[1,0,0],ap=None)
        else:
            c={**cur[1]}; c['dy']=list(c['dy']); c['a']=list(c['a']); r=g.random()
            if r<.2: c['k']=int(np.clip(c['k']+g.integers(-3,4),184,206))
            elif r<.35: c['g23']=int(g.integers(*GR[seed])); c['g12']=120-c['g23']+int(g.integers(0,3))
            elif r<.5: c['e']=int(g.integers(len(E0)))
            elif r<.6: i=g.integers(3); c['a'][i]=1-c['a'][i]
            elif r<.9: i=g.integers(3); c['dy'][i]+=float(g.normal(0,.15))
        k=c['k']; S=[k+c['g23']+c['g12'],k+c['g23'],k]; e=E0[c['e']]-OFF6; yw=[float(np.arctan2(*(e-(PT[i+1][S[i]]-OFF6))[[0,2]]))+c['dy'][i] for i in range(3)]
        (s,m),o=scene(e,S,[(c['a'][i],tm(S[i])) for i in range(3)],yw); C=[angles(e,x) for x in centres(s)]; b=(0,)
        dd=((C[1][0]-C[0][0]+np.pi)%(2*np.pi)-np.pi); A=[(C[0][0]+w*dd,C[0][1]+w*(C[1][1]-C[0][1])+v) for w in(.3,.5) for v in(-.04,.04)]
        if c['ap']: A=[(c['ap'][0]+dx,c['ap'][1]+d) for dx,d in [(0,0)]+[tuple(x) for x in g.normal(0,.015,(8,2))]]+A[:2]
        for y,p in A:
            q=fast(s,e,at_of(e,y,p),m).total
            if q>b[0]: b=(q,(y,p))
        if b[0]==0: continue
        c['ap']=b[1]; T=25*(1-(time.time()-t0)/secs)+1
        if cur is None or b[0]>=cur[0] or g.random()<np.exp((b[0]-cur[0])/T): cur=(b[0],c)
        if best is None or b[0]>best[0]: best=(b[0],c)
    return best
if __name__=='__main__':
    with mp.get_context('fork').Pool(4) as p:
        for b in sorted(p.map(an_,[(s,75) for s in range(4)]),key=lambda b:-b[0]): print(b[0],E0[b[1]['e']].round(),b[1])
