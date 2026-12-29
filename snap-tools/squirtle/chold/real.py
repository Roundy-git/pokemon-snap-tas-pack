import sys,json,pickle,random,time,os,math,itertools
from g2 import go
from g11 import ok
from oraclev import prun
from st4 import near
from geo2 import g as gnd
LB=pickle.load(open('/tmp/w/thrL.p','rb')); K=pickle.load(open('/tmp/w/bank.p','rb')); Zs=pickle.load(open('/tmp/w/zst.p','rb'))
sys.argv,SA=['x','0','0','bank'],sys.argv
import pl2; sys.argv=SA
PL=[]
for b in pickle.load(open('/tmp/w/pl2_72.p','rb')):
    for z,k in Zs.items():
        if b[1][0]==k: S=pl2.stands(K[k][0],b[1][1]); PL.append((b[0],z,b[1][1],b[1][2],{n:S[n][:2] for n in 'ABCE'}))
def thr(a,cx,R,s=14):
    return min(LB,key=lambda o:math.dist(o[6:8],a)+.12*abs(o[0]-cx)+R.gauss(0,s))
def cfg(R):
    sc,z,ap,E,S=PL[int(len(PL)*R.random()**1.3)]; c0=K[Zs[z]][1][0]; P=K[Zs[z]][0]
    use=[a for a in ap if any(math.dist(a,s)<56 for s in S.values())]; use=sorted(use,key=lambda a:-max(math.dist(a,P[n]) for n in 'ABCE' if math.dist(a,S[n])<56)); out=[]
    for i,a in enumerate(use): o=thr(a,c0+70+75*i,R); out.append([2+16*i,o[3],o[4]])
    return dict(**{'from':z},ap=out,plan=[list(S[n]) for n in 'ABCE'],rest=[list(a) for a in use],tz=round(18*len(out)+R.uniform(30,95)),xh=E[0]-R.uniform(70,150),xp=E[0]-R.uniform(50,90),mix=R.uniform(.05,.35),ph=R.uniform(40,60),so=R.randrange(6),win=66,dash=1,ig=80)
def mut(c,R):
    c=json.loads(json.dumps(c)); k=R.uniform(.15,1)
    for i,a in enumerate(c['ap']):
        r=R.random()
        if r<.35: a[1]+=R.gauss(0,18*k); a[2]+=R.gauss(0,18*k)
        elif r<.45 and i<len(c['rest']): o=thr(c['rest'][i],K[Zs[c['from']]][1][0]+70+75*i,R,25); a[1:]=[o[3],o[4]]
        if R.random()<.15: a[0]=max(0,a[0]+R.choice([-8,8,16]))
    if R.random()<.1 and len(c['ap'])>1: i=R.randrange(len(c['ap'])); c['ap'].pop(i); (c['rest'].pop(i) if i<len(c['rest']) else 0)
    if R.random()<.12: o=R.choice(LB); c['ap'].append([c['ap'][-1][0]+16,o[3],o[4]])
    if R.random()<.45: c['tz']=max(c['ap'][-1][0]+15,c['tz']+round(R.gauss(0,18*k)))
    if R.random()<.35: c['xh']+=R.gauss(0,25*k)
    if R.random()<.35: c['xp']+=R.gauss(0,25*k)
    if R.random()<.4: c['mix']=max(-.3,min(.9,c['mix']+R.gauss(0,.15*k)))
    if R.random()<.3: c['ph']+=R.gauss(0,10*k)
    if R.random()<.2: c['so']=R.randrange(6)
    return c
if __name__=='__main__':
    pre,lim,M=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]); f=f'/tmp/w/pool/{pre}.p'; T0=time.time(); st=pickle.load(open(f,'rb')) if os.path.exists(f) else dict(pool=[],gen=0)
    fit=lambda e:e['s']+(80 if e['f5']>=e['s'] else 0)
    while time.time()-T0<lim:
        R=random.Random(st['gen']*17+3); pool=st['pool']; el=[];c_={}
        for e in sorted(pool,key=lambda e:-fit(e)):
            z=e['c']['from']; c_[z]=c_.get(z,0)+1
            if c_[z]<=4: el.append(e)
        el=el[:12]; cs=[mut(R.choice(el[:R.choice([3,6,12])])['c'],R) if len(pool)>60 and R.random()<.8 else cfg(R) for _ in range(M)]
        for i,c in enumerate(cs): c['tag']=f"{pre}{st['gen']}_{i}"
        go(cs,'final.py',quiet=True); ph=[];me=[]
        for i,c in enumerate(cs):
            try: q=pickle.load(open(f"/tmp/w/{c['tag']}.ph",'rb'))
            except Exception: continue
            for j,p in enumerate(q):
                if ok(p) and near(p): ph.append(p); me.append((i,j))
        r=prun(ph) if ph else []
        for i,c in enumerate(cs):
            v=[(x['score'],j,x) for (a,j),x in zip(me,r) if a==i]
            if not v: continue
            b=max(v,key=lambda e:e[0]); pool.append(dict(c=c,s=b[0],j=b[1],x=b[2],f5=max((e[0] for e in v if sum(q>=4 for q in e[2]['clr'])>=5),default=0),m=(0,0)))
        st['gen']+=1; pickle.dump(st,open(f,'wb')); s=sorted(pool,key=lambda e:-e['s'])[:4]
        print(st['gen'],round(time.time()-T0),len(pool),[(q['s'],q['x']['same'],[z for z in q['x']['clr'] if z],q['c']['tag'],q['c']['from']) for q in s],'five',max(q['f5'] for q in pool),flush=True)
