# shooting method: one apple per Squirtle so each stops on a layout mark
import sys,json,pickle,random,time,os,math,itertools
import numpy as np
from g2 import go
from g11 import ok
from oraclev import prun
from geo2 import g as gnd
from lib import layouts
from st4 import near
land=lambda x,z: gnd(x/100,z/100)[1]=='7f4c00'
N='ABCE'
def start(t):
    if os.path.exists(f'/tmp/w/{t}.hs'):
        L,ev=pickle.load(open(f'/tmp/w/{t}.hs','rb')); k=[e for e in ev if e[1]=='gathered'][0][0]; r=next(r for r in L if r[0]==k); return r[1],{n:np.array([r[2][n][0],r[2][n][2]]) for n in N}
def shift(a,u):   # keep apple on land
    a=np.array(a,float)
    for _ in range(12):
        if land(*a): return a
        a=a-u*10
    return a
def plans(t,Ls):
    E,P=start(t); out=[]
    for li,l in enumerate(Ls):
        T=np.array(l[1])+l[2]
        for pm in itertools.permutations(range(4)):
            goal={n:T[pm[i]] for i,n in enumerate(N)}; ap={}
            for n in N:
                d=goal[n]-P[n]; m=np.linalg.norm(d); u=d/m if m>1 else np.array([0,1.]); ap[n]=shift(goal[n]+50*u,u)
            bad=sum(min(N,key=lambda q:np.linalg.norm(ap[q]-P[n]))!=n for n in N); tot=sum(np.linalg.norm(goal[n]-P[n]) for n in N)
            out.append((bad*150+tot+(5940-l[0])*1.5,t,li,pm,{n:ap[n].tolist() for n in N}))
    return sorted(out,key=lambda o:o[0])
def cfg(p,Ls,R):
    _,t,li,pm,ap=p; E,P=start(t); T=np.array(Ls[li][1])+Ls[li][2]
    od=sorted(N,key=lambda n:-np.linalg.norm(P[n]-T[pm[N.index(n)]])); ex=Ls[li][1][0]
    return dict(**{'from':t},ap=[[2+16*i]+ap[n] for i,n in enumerate(od)],own=od,li=li,pm=list(pm),tz=round(R.uniform(140,215)),xh=ex-R.uniform(110,200),xp=ex-90,dash=1,ig=80,mix=.25,ph=50,so=R.randrange(6),win=72)
def measure(c,Ls):
    """best frame: relative placement error vs chosen layout; also actual stops"""
    L=pickle.load(open(f"/tmp/w/{c['tag']}.sq",'rb')); l=Ls[c['li']]; T=l[2]; best=None
    sh=[int(x.split(',')[0][1:]) for x in open(f"/tmp/w/{c['tag']}.txt") if 'shot' in x]
    if not sh: return None
    for r in L:
        if r[0]<sh[0] or not all(n in r[2] for n in N): continue
        E=np.array([r[1][0],r[1][2]]); e={n:(T[c['pm'][i]]-(np.array([r[2][n][0],r[2][n][2]])-E)) for i,n in enumerate(N)}
        cost=math.sqrt(sum((v**2).sum() for v in e.values())/4)
        if best is None or cost<best[0]: best=(cost,r[0],{n:v.tolist() for n,v in e.items()},E.tolist())
    return best
def fix(c,m,R):
    c=json.loads(json.dumps(c)); f=R.choice([.5,.8,1.]); 
    for i,n in enumerate(c['own']):
        if i>=len(c['ap']): break
        v=np.array(m[2][n]); s=np.linalg.norm(v)
        if s>150: v*=150/s
        if R.random()<.85:
            a=np.array(c['ap'][i][1:])+v*f*R.uniform(.7,1.2)+np.array([R.gauss(0,6),R.gauss(0,6)])
            if land(*a): c['ap'][i][1:]=a.tolist()
    if R.random()<.4: c['tz']=max(c['ap'][-1][0]+20,c['tz']+round(R.gauss(0,10)))
    if R.random()<.4: c['xh']+=R.gauss(0,30)
    if R.random()<.3: c['xp']+=R.gauss(0,20)
    if R.random()<.2: c['mix']=min(.8,max(-.1,c['mix']+R.gauss(0,.1)))
    if R.random()<.2:   # reorder throws (keep apple-owner pairs)
        z=list(zip([a[1:] for a in c['ap']],c['own'])); R.shuffle(z)
        for a,(q,o),i in zip(c['ap'],z,range(9)): a[1:]=q; c['own'][i]=o
    if R.random()<.3: c['ig']=R.choice([0,40,60,80,110,160])
    if R.random()<.2: c['ap'][-1][0]+=R.choice([-6,6,15])
    if R.random()<.25: c['tz']=round(c['ap'][-1][0]+R.uniform(40,130)); c['xp']=R.uniform(120,240)
    if R.random()<.15: c['so']=R.randrange(6)
    if R.random()<.15: i,j=R.sample(range(4),2); c['ap'][i][1:],c['ap'][j][1:]=c['ap'][j][1:],c['ap'][i][1:]; c['own'][i],c['own'][j]=c['own'][j],c['own'][i]
    return c
fit=lambda x:x['score']
if __name__=='__main__':
    pre,lim,M,S=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]),sys.argv[4].split(','); T0=time.time(); f=f'/tmp/w/pool/{pre}.p'; Ls=layouts(5740)
    st=pickle.load(open(f,'rb')) if os.path.exists(f) else dict(pool=[],gen=0)
    if len(sys.argv)>5 and not st['pool']:
        o=pickle.load(open(f'/tmp/w/pool/{sys.argv[5]}.p','rb'))['pool']; st['pool']=sorted(o,key=lambda e:-e['s'])[:12]+sorted(o,key=lambda e:e['m'][0])[:14]
    allp=sorted(sum((plans(t,Ls)[:40] for t in S),[]),key=lambda o:o[0])
    while time.time()-T0<lim:
        R=random.Random(st['gen']*31+5); pool=st['pool']; cs=[]
        el=sorted(pool,key=lambda e:e['m'][0])[:12]; es=sorted(pool,key=lambda e:-e['s'])[:6]
        for i in range(M):
            if len(pool)>=M and R.random()<.88: q=R.choice(el if R.random()<.45 else es); cs.append(fix(q['c'],q['m'],R))
            else: cs.append(cfg(allp[int(len(allp)*R.random()**2.5)],Ls,R))
        for i,c in enumerate(cs): c['tag']=f"{pre}{st['gen']}_{i}"
        go(cs,'final.py',quiet=True); ph=[];me=[]
        for i,c in enumerate(cs):
            try: q=pickle.load(open(f"/tmp/w/{c['tag']}.ph",'rb'))
            except Exception: continue
            for j,p in enumerate(q):
                if ok(p) and near(p): ph.append(p); me.append((i,j))
        r=prun(ph) if ph else []
        for i,c in enumerate(cs):
            try: m=measure(c,Ls)
            except Exception as ex: m=None
            if not m: continue
            v=[(x['score'],j,x) for (a,j),x in zip(me,r) if a==i]; b=max(v,key=lambda e:e[0]) if v else (0,-1,None); f5=max((e[0] for e in v if sum(q>=4 for q in e[2]['clr'])>=5),default=0)
            pool.append(dict(c=c,m=m,s=b[0],j=b[1],x=b[2],f5=f5,v=[(e[0],e[1]) for e in v]))
        st['gen']+=1; pickle.dump(st,open(f,'wb'))
        e=sorted(pool,key=lambda e:e['m'][0])[:3]; s=sorted(pool,key=lambda e:-e['s'])[:3]
        print(st['gen'],round(time.time()-T0),len(pool),'err',[(round(q['m'][0]),q['s'],q['c']['tag'],q['c']['from'],q['c']['li']) for q in e],'| score',[(q['s'],q['x']['same'] if q['x'] else 0,[z for z in q['x']['clr'] if z] if q['x'] else 0,q['c']['tag'],q['c']['from'],round(q['m'][0])) for q in s],'five',max(q['f5'] for q in pool),flush=True)
