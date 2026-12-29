import sys; A_=sys.argv[:]; sys.argv=['x','1','1','40','/dev/null']; seed=int(A_[1]); qa,qb=float(A_[2]),float(A_[3]); sec=float(A_[4]); hmax=1500; smax=float(A_[5]); qc=float(A_[6])
from fast import *
random.seed(seed); base=[g for s,g in pickle.load(open('y1.p','rb'))[:30]]; t0=time.time(); best=[]
def st(g): g=dict(g); g['lat']=0; g['s']=min(g['s'],smax); g['A']=(qa,0,1,g['A'][3]); g['B']=(qb,0,1,g['B'][3]); return g
def mt(g,w):
    h=dict(g); f=lambda s: random.gauss(0,s*w)
    for k in random.sample(['s','yaw','pit','tA','tB','C','tC'],random.randint(1,3)):
        if k=='s': h['s']=min(max(h['s']+f(40),700),smax)
        elif k in('yaw','pit'): h[k]+=f(.05)
        elif k in('tA','tB','tC'): q,l,a,t=h[k[1]]; h[k[1]]=(q,l,a,(t+f(5))%100)
        else: q,l,a,t=h['C']; h['C']=((q+f(.08))%.9999 if qc<0 else qc,min(max(l+f(200),0),hmax),a,t)
    return h
while time.time()-t0<sec*.5:
    g=st(random.choice(base)); g['C']=(random.random() if qc<0 else qc,random.uniform(500,1200),0,0.); cur=fast(g)[1]
    for i in range(3000):
        h=mt(g,1-.85*i/3000); f=fast(h)[1]
        if f>cur or random.random()<math.exp((f-cur)/(30*(1-i/3000)+.4)): g,cur=h,f
    best.append((cur,id(g),g))
best.sort(key=lambda b:-b[0]); pool=[b[2] for b in best[:25]]; r=oracle.prun([photo(g) for g in pool],n=1); P=list(zip([x['score'] for x in r],pool,r))
key=lambda p:-(p[0]+.02*min(p[2]['clr'][1],768)+.01*min(p[2]['clr'][0],768))
while time.time()-t0<sec:
    P.sort(key=key); P=P[:40]; H=[mt(P[min(int(random.expovariate(.2)),len(P)-1)][1],random.choice((.05,.12,.25))) for _ in range(1500)]; H=sorted(H,key=lambda h:-fast(h)[1])[:170]; r=oracle.prun([photo(h) for h in H],n=1); P+=[(x['score'],h,x) for x,h in zip(r,H)]
P.sort(key=lambda p:-p[0]); s,g,x=P[0]
print(qa,qb,smax,qc,s,x['clr'][:3],x['tot'][:3],'C',[round(v,3) for v in g['C'][:2]],'t',[round(g[k][3],1) for k in 'ABC'],'s',round(g['s']),'yaw %.3f pit %.3f'%(g['yaw'],g['pit']),flush=True)
pickle.dump([(p[0],p[1]) for p in P[:80]],open('fs_%.4f_%.0f_%.2f.p'%(qb,smax,qc),'wb'))
