import sys; seed=int(sys.argv[1]); sec=float(sys.argv[2]); LM=float(sys.argv[3]); outn=sys.argv[4]; sys.argv=['x']
from fast import *
random.seed(seed); t0=time.time(); best=[]
def fix(g):
    for k in 'ABC': q,l,a,t=g[k]; g[k]=(q,max(0,min(l,{'A':800,'B':400,'C':2600}[k])),0,t)
    g['lat']=max(-LM,min(LM,g['lat'])); return g
def mt(g,w):
    h=mut(g,w)
    if random.random()<.35:
        k=random.choice('ACCB'); q,l,a,t=h[k]; h[k]=(q,l+random.gauss(0,(250 if k=='C' else 60)*w),a,t)
    if random.random()<.2: h['lat']=g['lat']+random.gauss(0,15*w)
    if random.random()<.15: k=random.choice('ABC'); q,l,a,t=h[k]; h[k]=(q,l,a,random.uniform(0,100))
    return fix(h)
def climb(g,cur,n,T0):
    bg,bf=g,cur
    for i in range(n):
        T_=T0*(1-i/n)+.4; h=mt(g,1-.9*i/n); f=fast(h)[1]
        if f>cur or random.random()<math.exp((f-cur)/T_): g,cur=h,f
        if cur>bf: bg,bf=g,cur
    return bf,bg
while time.time()-t0<sec:
    pool=[]; t1=time.time()
    while time.time()-t1<1.5:
        g=rnd(1); g['C']=(g['C'][0],random.uniform(200,1800),0,g['C'][3]); g['lat']=random.uniform(-LM,LM); g=fix(g)
        if geo_ok(g):
            m=aim(g)
            if abs((m[2][0]-g['yaw']+math.pi)%(2*math.pi)-math.pi)<.5 and abs(m[2][1]-g['pit'])<.4: pool.append((fast(g)[1],id(g),g))
    pool.sort(key=lambda x:-x[0])
    for f,_,g in pool[:2]:
        f,g=climb(g,f,2500,30); best.append((f,id(g),g))
    if len(best)%8==0: best.sort(key=lambda x:-x[0]); f,_,g=best[0]; f,g=climb(g,f,4000,8); best.append((f,id(g),g))
best.sort(key=lambda x:-x[0]); r=oracle.prun([photo(b[2]) for b in best[:20]],n=1); k=max(range(len(r)),key=lambda i:r[i]['score']); g=best[k][2]; E=eye(g['s'],g['lat'])
print('fast',[round(b[0]) for b in best[:4]],'real',sorted([x['score'] for x in r])[::-1][:4],r[k]['clr'][:3],r[k]['tot'][:3],'d',[round(np.linalg.norm(PT[q].at(g[q][0])[0]+[0,g[q][1],0]-E)) for q in 'ABC'],'s',round(g['s']),'lat',round(g['lat']),'lifts',[round(g[q][1]) for q in 'ABC'],'q',[round(g[q][0],3) for q in 'ABC'],'pit',round(math.degrees(g['pit'])),flush=True)
pickle.dump([(x['score'],b[2]) for x,b in zip(r,best)],open(outn,'wb'))
