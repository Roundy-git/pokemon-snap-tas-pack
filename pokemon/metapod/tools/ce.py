import sys; I=int(sys.argv[1]); N_=int(sys.argv[2]); sys.argv=['x',str(I),'62']
from jo import *
from sa import eye
class Z: pass
def sv(x):
    e=eye(x[0],x[1],x[2]); q=[(0,int(x[5])%40,2.124),(1,int(x[7]*.5)%40,x[8]+9.9*x[7]),(0,int(x[6])%40,2.124),(1,int(x[9]*.5)%40,436.516-2.97*x[9])]
    s_,m=scene(tuple(int(round(float(v)/100)*100) for v in e),tuple((a,t) for a,t,y in q))
    for k in range(4): move(s_,m,k,(PM[k][0],q[k][2],PM[k][1]),PM[k][2])
    s_['_a'][0][...]=s_['mats']; ee=np.array(e,np.float32); r=fast(s_,ee,at_of(ee,x[3],x[4]),m)
    c=sum(min(1,r.clr[k]/max(1,r.tot[k]))*(200+1.047*(r.clr[k]-4)) for k in range(4) if k!=r.idx); return r.total+(.35*(c-1000)+.25*(r.clr[r.idx]-820) if r.total>4500 else 0),r.total
best=[]; res=[]
while time.time()-t0<LIM:
    x=[.8513+rng.gauss(0,.003),.82+rng.gauss(0,.05),90+rng.gauss(0,5),W0+rng.gauss(0,.04),P0+rng.gauss(0,.02),rng.randrange(40),rng.choice([34,35,36,37,38]),rng.randrange(34,40),2.124,N_]; v=sv(x)
    for i in range(700):
        s=1-.8*i/700; y=list(x); 
        for j in rng.sample(range(8),rng.choice([1,2,3])):
            y[j]+= rng.gauss(0,[.001,.02,1.5,.015,.01][j])*s if j<5 else rng.choice([-1,1])
        if not(84<y[2]<112 and .6<y[1]<1 and 30<=y[7]<=41): continue
        u=sv(y)
        if u[0]>=v[0]: x,v=y,u
    res.append((v[1],v[0],[round(q,4) for q in x]))
res.sort(key=lambda r:-r[0]); print(I,N_,len(res),[r[0] for r in res][:15]); print(res[0],res[1])
pickle.dump(res,open('ce_%d.p'%I,'wb'))
