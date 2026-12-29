import sys; A=sys.argv[:]; sys.argv=['x','1','1','40','/dev/null']; seed=int(A[1]); mode=A[2]
from fast import *
random.seed(seed); base=[g for s,g in pickle.load(open('r1.p','rb'))[:25]]; t0=time.time(); best=[]
def cons(g,n):
    """n = steps since A was hit"""
    q=.4323+.00152*n; h=405-2.97*(n-41) if n>41 else 9.9*n; h=max(h,5)
    g['n']=n; t=g['A'][3]; g['A']=(q,h if mode=='hit' else 0,0,t); g['B']=(.5136,0,1,g['B'][3]); return g
def mt(g,w):
    h=dict(g); f=lambda s: random.gauss(0,s*w)
    for k in random.sample(['n','s','lat','yaw','pit','tA','tB','C','tC'],random.randint(1,3)):
        if k=='n': cons(h,min(max(h['n']+f(15),60),170))
        elif k=='s': h['s']=min(max(h['s']+f(50),0),arc[-1])
        elif k=='lat': h['lat']=min(max(h['lat']+f(15),-40),40)
        elif k in('yaw','pit'): h[k]+=f(.05)
        elif k in('tA','tB','tC'): q,l,a,t=h[k[1]]; h[k[1]]=(q,l,a,(t+f(5))%100)
        else: q,l,a,t=h['C']; h['C']=((q+f(.08))%.9999,min(max(l+f(200),0),1500),a,t)
    return h
while time.time()-t0<55:
    g=cons(dict(random.choice(base)),random.uniform(90,150)); cur=fast(g)[1]
    for i in range(3000):
        h=mt(g,1-.85*i/3000); f=fast(h)[1]
        if f>cur or random.random()<math.exp((f-cur)/(30*(1-i/3000)+.4)): g,cur=h,f
    best.append((cur,id(g),g))
best.sort(key=lambda b:-b[0]); pool=[b[2] for b in best[:30]]; r=oracle.prun([photo(g) for g in pool],n=1); P=list(zip([x['score'] for x in r],pool,r))
while time.time()-t0<82:
    P.sort(key=lambda p:-(p[0]+.01*min(p[2]['clr'][1],768))); P=P[:30]; H=[mt(P[min(int(random.expovariate(.2)),len(P)-1)][1],.12) for _ in range(1200)]; H=sorted(H,key=lambda h:-fast(h)[1])[:150]; r=oracle.prun([photo(h) for h in H],n=1); P+=[(x['score'],h,x) for x,h in zip(r,H)]
P.sort(key=lambda p:-p[0])
for s,g,x in P[:2]: print(mode,s,x['clr'][:3],x['tot'][:3],'n',round(g['n']),'A',[round(v,3) for v in g['A'][:2]],'C',[round(v,3) for v in g['C'][:2]],'s',round(g['s']),'lat',round(g['lat']),'pit %.1f'%math.degrees(g['pit']))
pickle.dump(P[:60],open('c%s%d.p'%(mode,seed),'wb'))
