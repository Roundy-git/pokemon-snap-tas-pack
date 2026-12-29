import sys,json,pickle,random,time,os,shutil
from srch import *
KS=780
def mk(tags):
    pool=pickle.load(open('/tmp/w/pool/all.p','rb')); D={e[0]['tag']:e[0] for e in pool}
    js=[dict(D[t],tag='S'+t,save=KS,photo=None,lureend=2000,flute=None,end=KS+95) for t in tags]; go(js,quiet=True)
    for t in tags: shutil.copy(f'run_S{t}/state/S{t}.st',f'/tmp/w/S{t}.st'); print(t,os.path.getsize(f'/tmp/w/S{t}.st'))
def rnd2(R,tags,base):
    t=R.choice(tags); c=json.loads(json.dumps(base[t])); c['from']='S'+t; c['k0']=KS; old=[a for a in c['ap'] if a[0]>=KS-25]
    ap=[]; q=KS+4+R.uniform(0,15)
    for i in range(R.choice([0,1,1,2,2,3])): ap.append([round(q),R.uniform(-60,200),R.uniform(4400,4600)]); q+=R.uniform(15,35)
    c['ap']=ap; c['photo']=c['lureend']=round(R.uniform(828,885)); c.update(mix=R.uniform(.3,1.),bo=R.uniform(-.3,.9),every=6,so=R.randrange(6),ph=R.uniform(30,62),flute=R.choice([None,None,c['photo']]),end=965); return c
def mut2(c,R):
    c=json.loads(json.dumps(c)); k=R.uniform(.2,1)
    for a in c['ap']:
        if R.random()<.6: a[0]=max(KS+3,a[0]+round(R.gauss(0,6*k))); a[1]+=R.gauss(0,30*k); a[2]+=R.gauss(0,25*k)
    if R.random()<.4: c['photo']=c['lureend']=min(900,max(815,round(c['photo']+R.gauss(0,8*k))))
    if R.random()<.4: c['mix']=min(1.1,max(.1,c['mix']+R.gauss(0,.15*k)))
    if R.random()<.3: c['bo']+=R.gauss(0,.2*k)
    if R.random()<.3: c['ph']+=R.gauss(0,8*k)
    if R.random()<.3: c['so']=R.randrange(6)
    if R.random()<.15: c['flute']=None if c['flute'] else c['photo']
    if R.random()<.12 and c['ap']: c['ap'].pop(R.randrange(len(c['ap'])))
    if R.random()<.12 and len(c['ap'])<4: c['ap'].append([(c['ap'][-1][0] if c['ap'] else KS)+20,R.uniform(-60,200),R.uniform(4400,4600)])
    if c['flute']: c['flute']=c['photo']
    return c
if __name__=='__main__':
    tags=sys.argv[4].split(','); T=time.time(); gen=int(sys.argv[1]); lim=float(sys.argv[2]); N=int(sys.argv[3])
    if sys.argv[5:]==['mk']: mk(tags)
    pool0=pickle.load(open('/tmp/w/pool/all.p','rb')); base={e[0]['tag']:e[0] for e in pool0}; f='/tmp/w/pool/s2.p'
    fit=lambda x:x['score']+(150 if sum(q>=4 for q in x['clr'])>=5 else 0)
    while time.time()-T<lim:
        R=random.Random(1000+gen); pool=pickle.load(open(f,'rb')) if os.path.exists(f) else []
        best=sorted(pool,key=lambda e:-e[2])[:8]; cs=[mut2(R.choice(best)[0],R) if best and R.random()<.65 else rnd2(R,tags,base) for _ in range(N)]
        o=ev(cs,gen+500); gen+=1
        for c,v in o: b=max(v,key=lambda e:fit(e[2])); pool.append((c,[(s,j,x) for s,j,x,p in v],fit(b[2]),b[3],b[2]))
        pickle.dump(pool,open(f,'wb'))
        t=sorted(pool,key=lambda e:-e[2]); print(gen,round(time.time()-T),len(pool),[(e[4]['score'],e[4]['same'],[q for q in e[4]['clr'] if q],e[0]['tag'],e[0]['from']) for e in t[:4]],flush=True)
