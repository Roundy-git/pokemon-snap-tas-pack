from ks import *; import sys,time
sd=int(sys.argv[1]); rng=np.random.default_rng(sd); L.sete(.04,0); L.search(3,sd,-1,3,160,200,1.6,1.76,1,np.zeros(24).ctypes.data_as(dp),1)
B=[p[2] for p in pickle.load(open('ev1.p','rb'))[:60]]; t=time.time(); R=[]
def sm():
    u=rng.random()
    return 0. if u<.5 else 400. if u<.7 else rng.uniform(0,400)
while time.time()-t<50:
    s=[sm() for _ in range(6)]
    if sd%4<2: s[4]=[0,100,200,300,350,380,400][len(R)%7]
    best=None
    for r in range(2):
        q=B[rng.integers(len(B))].copy(); q[5:]=s
        if r==1: q[2]-=.15; q[4]=170; q[3]=.2
        q=np.ascontiguousarray(q); L.climb(3,q.ctypes.data_as(dp),1500,0,160,200,1.6,1.76); a=score(3,q)
        if best is None or a[1]>best[0]: best=(a[1],q.copy(),a[2][:,3])
    R.append(best)
pickle.dump(R,open('sd%d.p'%sd,'wb'))
