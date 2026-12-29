from zb import *; import time; from multiprocessing import Pool
# best score for fixed spawn gaps. args: secs dipmask then g1,g2 pairs
SEC=float(sys.argv[1]); M=[float(x) for x in sys.argv[2].split(',')]; G=[tuple(map(float,a.split(','))) for a in sys.argv[3:]]
L.setdip(128.7); L.setmask(*M); L.setrate(.27); L.setzoff(120); L.setgap(1,1); L.setlim(0,len(RAIL)-1)
S=sorted(sum(list(pickle.load(open('g965.p','rb')).values()),[])+sum([pickle.load(open(i,'rb')) for i in ('r_1,0,1.p','m_1,1,1_128.7.p','r_0,0,1.p','r_1,0,0.p','r_0,0,0.p','n_1,1,1_128.7.p')],[]),key=lambda r:-r[0]); U=[]
for r in S:
    if all(abs(r[3][:3]-u[3][:3]).sum()+abs(r[3][7]-u[3][7])*2>8 for u in U): U.append(r)
def f(j):
    k,g=j; t=time.time(); rng=np.random.default_rng(k); L.setfix(*g); P=[]; n=0
    for r in U[k::4][:10]: v,x,q=anneal(r[2],1500,k,r[3]); P.append((v,x,r[2],q))
    P.sort(key=lambda r:-r[0]); P=P[:6]
    while time.time()-t<SEC:
        i=int(len(P)*rng.random()**1.7); r=P[i]; q=r[3].copy(); 
        if rng.random()<.6: q[:3]+=rng.normal()*25
        if rng.random()<.5: q[7]+=rng.integers(-5,6)
        if rng.random()<.3: q[8:]=rng.uniform(0,128,3)
        v,x,q=anneal(r[2],4000,int(rng.integers(1e9)),q)
        if v>r[0]: P[i]=(v,x,r[2],q)
        P.sort(key=lambda r:-r[0])
    return g,P
if __name__=='__main__':
    with Pool(4) as p: R=p.map(f,[(k,g) for g in G for k in range(4)],chunksize=1)
    O={}
    for g,P in R: O.setdefault(g,[]).extend(P)
    for g,P in O.items():
        P.sort(key=lambda r:-r[0]); print(g)
        for r in P[:3]: q=r[3]; print('  ',round(r[0]),r[1],'main',r[2],'aLOW',round(q[2]),'z',round(eye(q)[2]),'off',round(q[4]),'ph',int(q[7])%32,'dip',q[8:].round().tolist(),'clr',score(r[2],q)[2][:,3].tolist())
    pickle.dump(O,open('g1_%s.p'%sys.argv[2],'wb'))
