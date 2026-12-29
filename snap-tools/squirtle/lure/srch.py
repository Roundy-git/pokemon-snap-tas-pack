import random,sys,pickle,json,time,os,subprocess
from g2 import go
from g11 import ok
from oraclev import prun
def rnd(R):
    c=dict(tag='',end=960,**{'from':R.choice(['V5','V1','X5','X4','V5','V2'])})
    ap=[]; t=560
    for i in range(R.choice([1,2])): ap.append([t,R.uniform(-160,60),R.uniform(4330,4500)]); t+=R.uniform(15,50)
    t=R.uniform(690,745)
    for i in range(R.choice([2,3,4,5])): ap.append([round(t),R.uniform(-80,190),R.uniform(4470,4600)]); t+=R.uniform(15,35)
    pk=round(R.uniform(835,880)); c.update(ap=ap,photo=pk,lureend=pk,flute=R.choice([None,pk]),mix=R.uniform(.5,1),bo=R.uniform(-.2,.8),every=9,ph=R.uniform(35,60)); return c
def mut(c,R):
    c=json.loads(json.dumps(c)); k=R.uniform(.3,1)
    for a in c['ap']:
        if R.random()<.5: a[0]+=round(R.gauss(0,8*k)); a[1]+=R.gauss(0,35*k); a[2]+=R.gauss(0,30*k)
    if R.random()<.3: c['photo']=c['lureend']=round(c['photo']+R.gauss(0,8))
    if R.random()<.3: c['mix']=min(1.05,max(.3,c['mix']+R.gauss(0,.12)))
    if R.random()<.3: c['bo']+=R.gauss(0,.2)
    if R.random()<.2: c['ph']+=R.gauss(0,8)
    if R.random()<.2: c['flute']=R.choice([None,c['photo'],c['photo']+20])
    if R.random()<.2 and len(c['ap'])>2: c['ap'].pop(R.randrange(1,len(c['ap'])))
    if R.random()<.2: c['ap'].append([c['ap'][-1][0]+20,R.uniform(-80,190),R.uniform(4470,4600)])
    if c['flute'] is not None: c['flute']=c['photo']+R.choice([0,0,20])
    return c
def ev(cs,gen):
    for i,c in enumerate(cs): c['tag']=f'g{gen}_{i}'
    go(cs,quiet=True); ph=[];me=[]
    for i,c in enumerate(cs):
        try: q=pickle.load(open(f"/tmp/w/{c['tag']}.ph",'rb'))
        except Exception: continue
        for j,p in enumerate(q):
            if ok(p): ph.append(p); me.append((i,j))
    r=prun(ph); out=[]
    for i,c in enumerate(cs):
        v=[(x['score'],j,x,p) for (a,j),x,p in zip(me,r,ph) if a==i]
        if v: out.append((c,v))
    return out
if __name__=='__main__':
    gen=int(sys.argv[1]); N=int(sys.argv[2]); R=random.Random(gen); f='/tmp/w/pool/all.p'
    pool=pickle.load(open(f,'rb')) if os.path.exists(f) else []
    # fitness: score, plus credit when all five are clearly visible
    fit=lambda x:x['score']+(150 if sum(q>=4 for q in x['clr'])>=5 else 0)
    best=sorted(pool,key=lambda e:-e[2])[:10]
    cs=[mut(R.choice(best)[0],R) if best and R.random()<float(sys.argv[3]) else rnd(R) for _ in range(N)]
    t=time.time(); o=ev(cs,gen)
    for c,v in o:
        b=max(v,key=lambda e:fit(e[2])); pool.append((c,[(s,j,x) for s,j,x,p in v],fit(b[2]),b[3],b[2]))
    pickle.dump(pool,open(f,'wb')); print('runs',len(o),'time',round(time.time()-t),'pool',len(pool))
    for c,v,ft,p,x in sorted(pool,key=lambda e:-e[2])[:5]: print(x['score'],ft,'same',x['same'],'clr',[q for q in x['clr'] if q],'tot',[q for q in x['tot'] if q],c['tag'],c['from'],'ph',c['photo'])
    five=[x for e in pool for s,j,x in e[1] if sum(q>=4 for q in x['clr'])>=5]; print('photos with 5 visible:',len(five),max([x['score'] for x in five],default=None))
