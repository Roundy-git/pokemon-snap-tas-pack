import sys; H=float(sys.argv[1]); LM=float(sys.argv[2]); seed=int(sys.argv[3])
sys.argv=['x']
from fast import *
import opt
random.seed(seed); t0=time.time(); best=[]
def ok(g):
    if not geo_ok(g): return 0
    m=aim(g); return abs((m[2][0]-g['yaw']+math.pi)%(2*math.pi)-math.pi)<.5
def mt(g,w):
    h=mut(g,w); h['C']=(h['C'][0],H,h['C'][2],h['C'][3]); l=g['lat']+(random.gauss(0,15*w) if random.random()<.3 else 0); h['lat']=max(-LM,min(LM,l)); return h
while time.time()-t0<42:
    pool=[]; t1=time.time()
    while time.time()-t1<2:
        g=rnd(1); g['C']=(g['C'][0],H,0,g['C'][3]); g['lat']=random.uniform(-LM,LM)
        if ok(g): pool.append((fast(g)[1],id(g),g))
    pool.sort(key=lambda x:-x[0])
    for f,_,g in pool[:3]:
        cur=f
        for i in range(3500):
            T_=25*(1-i/3500)+.5; h=mt(g,1-.85*i/3500); f=fast(h)[1]
            if f>cur or random.random()<math.exp((f-cur)/T_): g,cur=h,f
        best.append((cur,id(g),g))
best.sort(key=lambda x:-x[0]); r=oracle.prun([photo(b[2]) for b in best[:12]],n=1); k=max(range(len(r)),key=lambda i:r[i]['score']); g=best[k][2]; E=eye(g['s'],g['lat'])
print('H',H,'lat',LM,'fast',[round(b[0]) for b in best[:3]],'real',r[k]['score'],r[k]['clr'][:3],'d',[round(np.linalg.norm(PT[q].at(g[q][0])[0]+[0,g[q][1],0]-E)) for q in 'ABC'],'s',round(g['s']),'lat',round(g['lat']),'liftA',round(g['A'][1]),flush=True)
pickle.dump(best,open('L%d_%d.p'%(H,LM),'wb'))
