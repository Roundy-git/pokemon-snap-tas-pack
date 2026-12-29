import sys,json,pickle,random,time,os,shutil
from g2 import go
from g11 import ok
from oraclev import prun
from geo2 import g as gnd
TG=[(120,4528),(138,4455),(-16,4456),(44,4579)]
land=lambda x,z: gnd(x/100,z/100)[1]=='7f4c00'
def spot(R):
    while 1:
        t=R.choice(TG); x,z=t[0]+R.gauss(0,60),t[1]+R.gauss(0,50)
        if land(x,z): return [x,z]
def rnd(R,S):
    f=R.choice(S); far=f in('I5','I8','H0'); ap=[]; q=2
    for i in range(R.choice([4,5,6,7,8]) if far else R.choice([2,3,4,5])): ap.append([round(q)]+spot(R)); q+=R.uniform(14,45 if far else 30)
    return dict(tag='',**{'from':f},ap=ap,tz=round(q+R.uniform(20,130)),xp=R.uniform(60,240),xh=R.uniform(-50,190),mix=R.uniform(0,.5),ph=R.uniform(30,65),so=R.randrange(6))
def mut(c,R):
    c=json.loads(json.dumps(c)); k=R.uniform(.15,1)
    for a in c['ap']:
        if R.random()<.5:
            x,z=a[1]+R.gauss(0,30*k),a[2]+R.gauss(0,30*k)
            if land(x,z): a[1],a[2]=x,z
        if R.random()<.2: a[0]=max(0,a[0]+round(R.gauss(0,6*k)))
    if R.random()<.4: c['tz']=max(c['ap'][-1][0]+15 if c['ap'] else 5,c['tz']+round(R.gauss(0,15*k)))
    if R.random()<.4: c['xp']+=R.gauss(0,30*k)
    if R.random()<.3: c['xh']=c.get('xh',100)+R.gauss(0,30*k)
    if R.random()<.4: c['mix']=max(-.2,min(.8,c['mix']+R.gauss(0,.12*k)))
    if R.random()<.3: c['ph']+=R.gauss(0,10*k)
    if R.random()<.2: c['so']=R.randrange(6)
    if R.random()<.1 and len(c['ap'])>1: c['ap'].pop(R.randrange(len(c['ap'])))
    if R.random()<.12: c['ap'].append([(c['ap'][-1][0] if c['ap'] else 0)+18]+spot(R)); c['tz']=max(c['tz'],c['ap'][-1][0]+15)
    return c
import math,struct
def near(p):
    E=struct.unpack('>3f',p[8:20]); d=[math.dist((E[0],E[2]),(struct.unpack('>f',p[0x28+24*i:0x2c+24*i])[0],struct.unpack('>f',p[0x30+24*i:0x34+24*i])[0])) for i in range(12) if struct.unpack('>I',p[0x20+24*i:0x24+24*i])[0]>>19==7]
    return bool(d) and min(d)<345
fit=lambda x:x['score']+(100 if sum(q>=4 for q in x['clr'])>=5 else 0)
def ev(cs,gen,pre):
    for i,c in enumerate(cs): c['tag']=f'{pre}{gen}_{i}'
    go(cs,'final.py',quiet=True); ph=[];me=[]
    for i,c in enumerate(cs):
        try: q=pickle.load(open(f"/tmp/w/{c['tag']}.ph",'rb'))
        except Exception: continue
        for j,p in enumerate(q):
            if ok(p) and near(p): ph.append(p); me.append((i,j))
    r=prun(ph) if ph else []; out=[]
    for i,c in enumerate(cs):
        v=[(x['score'],j,x,p) for (a,j),x,p in zip(me,r,ph) if a==i]
        if v: b=max(v,key=lambda e:fit(e[2])); out.append((c,[(s,j,x) for s,j,x,p in v],fit(b[2]),b[3],b[2]))
    return out
if __name__=='__main__':
    pre,gen,lim,N,S,pr=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),sys.argv[5].split(','),float(sys.argv[6]); f=f'/tmp/w/pool/{pre}.p'; T0=time.time()
    while time.time()-T0<lim:
        R=random.Random(hash((pre,gen)) if 0 else gen*7919+len(pre)); pool=pickle.load(open(f,'rb')) if os.path.exists(f) else []
        best=sorted(pool,key=lambda e:-e[2])[:10]; cs=[mut(R.choice(best)[0],R) if len(pool)>30 and R.random()<pr else rnd(R,S) for _ in range(N)]
        o=ev(cs,gen,pre); gen+=1; pool+=o; pickle.dump(pool,open(f,'wb'))
        t=sorted(pool,key=lambda e:-e[2]); five=max((x['score'] for e in pool for s,j,x in e[1] if sum(q>=4 for q in x['clr'])>=5),default=0)
        print(gen,round(time.time()-T0),len(pool),'five',five,[(e[4]['score'],e[4]['same'],[q for q in e[4]['clr'] if q],e[0]['tag'],e[0]['from']) for e in t[:3]],flush=True)
