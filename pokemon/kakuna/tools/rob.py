from ks import *; import sys,time
nm=sys.argv[1]; L.sete(.04,0); rng=np.random.default_rng(5); sa=float(sys.argv[2]); N=36
C={'rise':((1.6805,.999,1.706,.322,178),(168,186)),'fall':((1.674,.96,1.45,-.0,50),(40,62)),'hang':((1.6745,.96,1.45,-.065,142),(130,154))}[nm]
def sm(r):
    u=r.random(); return 0. if u<.5 else 400. if u<.7 else r.uniform(0,400)
def draw(r,n): return [(r.normal(0,.0012),abs(r.normal(0,.01)),r.normal(0,sa),r.normal(0,sa),2*round(r.normal(0,.8)),[sm(r) for _ in range(6)]) for _ in range(n)]
def app(q,d): return [q[0]+d[0],min(1,max(0,q[1]-d[1])),q[2]+d[2],q[3]+d[3],round(q[4])+d[4]]+list(d[5])
D=draw(rng,N)
def obj(q): s=[score(3,app(q,d))[0] for d in D]; return np.mean([1/(1+math.exp(-(x-4590)/35)) for x in s])+.02*np.mean([max(x,3500) for x in s])/4600
best=np.array(C[0]); b=obj(best); t=time.time()
while time.time()-t<48:
    k=10**(-1.2*rng.random()); q=best+k*rng.normal(size=5)*(.002,.02,.04,.04,4)*(rng.random(5)<.6); q[1]=min(1,max(0,q[1])); q[4]=min(C[1][1],max(C[1][0],q[4])); v=obj(q)
    if v>b: best,b=q,v
print(nm,sa,best.round(4),round(b,3)); pickle.dump((best,[app(best,d) for d in draw(np.random.default_rng(9),700)]),open('rob_%s_%g.p'%(nm,sa),'wb'))
