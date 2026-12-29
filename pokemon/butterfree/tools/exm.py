import sys; A_=sys.argv[:]; sys.argv=['x','1','1','40','/dev/null']
from fast import *
seed,sec,lo,hi=int(A_[1]),float(A_[2]),int(A_[3]),int(A_[4]); random.seed(seed); t0=time.time(); ride={a[0]:a[3] for a in pickle.load(open(A_[5] if len(A_)>5 else 'rideM_0.p','rb'))}
def fix(k,v):
    q,h,y,t,p=v; w=np.array(p)+O; T=PT[k]; m=np.abs((T.q-q+.5)%1-.5)<.03; d=np.where(m,(T.x[:,0]-w[0])**2+(T.x[:,2]-w[2])**2,1e18); i=int(np.argmin(d)); return (float(T.q[i]),float(w[1]-T.x[i,1]),1 if h else 0,t)
G={st:{k:fix(k,a[k]) for k in 'ABC'} for st,a in ride.items()}
def mk(st,s,yaw,pit):
    g=dict(s=s,lat=0,yaw=yaw,pit=pit)
    g.update(G[st])
    return g
if seed==1: print(G[352])
R=[]; steps=[s for s in ride if lo<=s<=hi and s%2==0]; n=0
while time.time()-t0<sec*.75:
    st=steps[n%len(steps)]; n+=1; p=[random.uniform(1000,1070),random.uniform(-.3,-.1),random.uniform(.6,.7)]; cur=fast(mk(st,*p))[1]
    for i in range(900):
        w=1-.9*i/900; h=[min(max(p[0]+random.gauss(0,25*w),930),1100),p[1]+random.gauss(0,.04*w),p[2]+random.gauss(0,.03*w)]; f=fast(mk(st,*h))[1]
        if f>cur or random.random()<math.exp((f-cur)/(30*(1-i/900)+.4)): p,cur=h,f
    R.append((cur,st,p))
best={}
for c,st,p in R:
    if st not in best or c>best[st][0]: best[st]=(c,p)
H=[(st,[p[0]+random.gauss(0,a*8),p[1]+random.gauss(0,a*.01),p[2]+random.gauss(0,a*.01)]) for st,(c,p) in best.items() for a in [0]+[1]*20]
x=oracle.prun([photo(mk(st,*p)) for st,p in H],n=1); out={}
for (st,p),a in zip(H,x):
    if st not in out or a['score']>out[st][0]: out[st]=(a['score'],p,a['clr'][:3],a['tot'][:3])
for st in sorted(out): print(st,out[st][0],'s %.0f yaw %.3f pit %.3f'%tuple(out[st][1]),*out[st][2:],flush=True)
