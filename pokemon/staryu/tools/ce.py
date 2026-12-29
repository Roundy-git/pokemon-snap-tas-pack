from S import *
import random,time,multiprocessing as mp
CY={t:(lambda m:(m[:,1].min()+m[:,1].max())/2)(M[(0,float(t))][0].reshape(-1,3)) for t in range(94)}
def mk(v):
    ms=[]
    for i in range(3):
        d,a,p,y,t=v[5*i:5*i+5]; t=int(t)%94
        ms.append((d*math.cos(p)*math.sin(a),d*math.sin(p)-CY[t],d*math.cos(p)*math.cos(a),a+math.pi+y,0,t))
    return ms
def run(a):
    seed,dmin,dmax=a; R=random.Random(seed); best=(-1,)
    def init(): return [R.uniform(330,520),R.uniform(-.1,.1),R.uniform(-.1,.1),R.uniform(-.2,.2),R.uniform(0,94)]+[z for _ in range(2) for z in (R.uniform(dmin,dmax),R.uniform(-.35,.35),R.uniform(-.25,.25),R.uniform(-3.1,3.1),R.uniform(0,94))]
    v=init(); s=score((0,0,0),0,0,mk(v))[0]; t0=time.time(); T=25
    while time.time()-t0<T:
        f=(time.time()-t0)/T; w=v[:]; sc=10**(-2*R.random())
        for _ in range(R.randint(1,3)):
            k=R.randrange(15); w[k]+=R.gauss(0,1)*sc*(80,.15,.12,.8,20)[k%5]
        for i in (1,2): w[5*i]=min(dmax,max(dmin,w[5*i]))
        w[0]=max(250,w[0])
        q=score((0,0,0),0,0,mk(w))[0]
        if q>=s or R.random()<math.exp((q-s)/(60*.02**f)): v,s=w,q
        if s>best[0]: best=(s,v[:])
    return best
if __name__=='__main__':
    for rng in ((500,500),(500,2500)):
        with mp.Pool(4) as p: r=p.map(run,[(i,)+rng for i in range(4)],1)
        r.sort(key=lambda a:-a[0])
        for s,v in r[:2]: q=score((0,0,0),0,0,mk(v)); print(rng,round(s),[round(x,2) for x in v],q[1],q[2][:,[2,3]].tolist())
        pickle.dump(r,open('ce_%d.p'%rng[1],'wb'))
