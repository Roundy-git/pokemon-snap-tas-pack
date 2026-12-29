import pickle,math,random,sys,time,glob
import numpy as np
from oraclev import *
from geo2 import g
RS=pickle.load(open('/tmp/w/thrL.p','rb'))
SP=sorted(set((o[6],o[7]) for o in RS))
def st_(t):
    L,ev=pickle.load(open(f'/tmp/w/{t}.hs','rb')); k=[e for e in ev if e[1]=='gathered'][0][0]; r=next(r for r in L if r[0]==k); return {n:(r[2][n][0],r[2][n][2]) for n in 'ABCDE'},r[1]
ST=pickle.load(open('/tmp/w/bank.p','rb')) if sys.argv[3:4]==['bank'] else {t:st_(t) for t in sys.argv[3].split(',')} if len(sys.argv)>3 else {}
EY=[]
for f in glob.glob('/tmp/w/U*_*.sq')[:120]:
    for r in pickle.load(open(f,'rb')):
        if 150<r[1][0]<420: EY.append(r[1])
base4=struct.unpack('>I',base[0x20:0x24])[0]; HD=(7<<19)|0x12050; ID=7<<19
near=lambda p,R,k,s: min(random.sample(SP,min(len(SP),40)),key=lambda q:math.dist(q,p)+random.gauss(0,s))
BANK=[]
for f in glob.glob('/tmp/w/U*_*.sq')[:60]+glob.glob('/tmp/w/P*_*.sq')[:60]:
    BANK+=[(r[2]['D'][0],r[2]['D'][2]) for r in pickle.load(open(f,'rb'))[150::25] if 'D' in r[2]]
def fmk(s):
    AP,E,yaw,pit,ts,d=s; Q=[]
    for a,th in AP:
        q=(a[0]-50*math.sin(th),a[1]-50*math.cos(th),th); 
        if hgt(*q[:2])[1]!='7f4c00': return None
        if any(hgt(a[0]-r*math.sin(th),a[1]-r*math.cos(th))[1]!='7f4c00' for r in (90,130,170)): return None
        Q.append(q)
    for i in range(4):
        for j in range(i):
            if math.dist(Q[i][:2],Q[j][:2])<45: return None
    if min(math.dist(q[:2],(E[0],E[2])) for q in Q)<150: return None
    return rec(Q,E,yaw,pit,ts,d)
def finit():
    AP=[(random.choice(SP),random.uniform(-math.pi,math.pi)) for _ in range(4)]; E=random.choice(EY); m=min(AP,key=lambda a:math.dist(a[0],(E[0],E[2])))[0]
    return (AP,E,math.atan2(m[0]-E[0],m[1]-E[2])+random.uniform(-.3,.3),random.uniform(-.1,.12),[random.uniform(4,40) for _ in range(4)],random.choice(BANK))
def fmut(s):
    AP,E,yaw,pit,ts,d=s; AP=list(AP); k=random.choice([.3,1])
    if random.random()<.7:
        i=random.randrange(4); a,th=AP[i]; r=random.random()
        if r<.5: a=min(random.sample(SP,min(len(SP),80)),key=lambda q:math.dist(q,a)+random.gauss(0,20))
        elif r<.6: a=random.choice(SP)
        AP[i]=(a,th+random.gauss(0,.5*k))
    if random.random()<.25: E=min(random.sample(EY,30),key=lambda q:abs(q[0]-E[0]-random.gauss(0,20)))
    if random.random()<.5: yaw+=random.gauss(0,.07*k); pit+=random.gauss(0,.05*k)
    if random.random()<.2: ts=[random.uniform(4,40) if random.random()<.4 else x for x in ts]
    if random.random()<.2: d=random.choice(BANK)
    return (AP,E,yaw,pit,ts,d)
def stands(P,ap):
    out={}
    for n in 'ABCE':
        a=min(ap,key=lambda a:math.dist(a,P[n])); d=math.dist(a,P[n])
        if d>600: return None
        u=((P[n][0]-a[0])/max(d,1),(P[n][1]-a[1])/max(d,1)); r=min(50,d); out[n]=(a[0]+u[0]*r,a[1]+u[1]*r,math.atan2(-u[0],-u[1]),a)
    return out
def hgt(x,z): return g(x/100,z/100)
def mk(s):
    t,ap,E,yaw,pit,ts=s; P,_=ST[t]; S=stands(P,ap)
    if not S: return None
    Q=[S[n] for n in 'ABCE']
    for i in range(4):
        if hgt(*Q[i][:2])[1]!='7f4c00': return None
        for j in range(i):
            if math.dist(Q[i][:2],Q[j][:2])<38: return None
    if min(math.dist(q[:2],(E[0],E[2])) for q in Q)<150: return None
    return rec(Q,E,yaw,pit,ts,P['D'])
def rec(Q,E,yaw,pit,ts,d):
    p=base[:8]+struct.pack('>6f',E[0],E[1],E[2]-4000,E[0]+20*math.cos(pit)*math.sin(yaw),E[1]+20*math.sin(pit),E[2]-4000+20*math.cos(pit)*math.cos(yaw))+base[32:]
    ent=[(HD,ts[i],q[0],hgt(*q[:2])[0]*100,q[1]-4000,q[2]%(2*math.pi)) for i,q in enumerate(Q)]; ent.append((ID,12.,d[0],hgt(*d)[0]*100,d[1]-4000,math.atan2(E[0]-d[0],E[2]-d[1])%(2*math.pi)))
    o=0x20; rc=p[:0x20]
    for i in range(12):
        rc+= struct.pack('>I5f',*ent[i]) if i<len(ent) else struct.pack('>I',0xffffffff)+base[o+24*11+4:o+24*12]
    return rc+p[0x20+24*12:]
KS_=list(ST)
def init():
    t=random.choice(list(ST)); ap=[random.choice(SP) for _ in range(random.choice([2,3,4,4]))]; E=random.choice(EY); S=stands(ST[t][0],ap)
    if not S: return None
    m=min(S.values(),key=lambda q:math.dist(q[:2],(E[0],E[2]))); return (t,ap,E,math.atan2(m[0]-E[0],m[1]-E[2])+random.uniform(-.25,.25),random.uniform(-.12,.15),[random.uniform(4,40) for _ in range(4)])
def mut(s):
    t,ap,E,yaw,pit,ts=s; ap=list(ap); r=random.random(); k=random.choice([.3,1])
    if r<.4: i=random.randrange(len(ap)); ap[i]=min(random.sample(SP,60),key=lambda q:math.dist(q,ap[i])) if random.random()<.6 else random.choice(SP)
    elif r<.47 and len(ap)<5: ap.append(random.choice(SP))
    elif r<.54 and len(ap)>1: ap.pop(random.randrange(len(ap)))
    elif r<.7: E=min(random.sample(EY,30),key=lambda q:abs(q[0]-E[0]-random.gauss(0,20)))
    elif r<.82: t=min(random.sample(KS_,min(len(KS_),60)),key=lambda q:sum(math.dist(ST[q][0][n],ST[t][0][n]) for n in 'ABCE')+random.gauss(0,60))
    if random.random()<.6: yaw+=random.gauss(0,.07*k); pit+=random.gauss(0,.05*k)
    if random.random()<.2: ts=[random.uniform(4,40) if random.random()<.4 else x for x in ts]
    return (t,ap,E,yaw,pit,ts)
FREE=len(sys.argv)>4 and sys.argv[4]=='free'
if FREE: mk,init,mut=fmk,finit,fmut
if __name__=='__main__':
    random.seed(int(sys.argv[1])); LIM=float(sys.argv[2]); T0=time.time(); best=[b for b in pickle.load(open(sys.argv[5],'rb')) if b[1][0] in ST or FREE] if len(sys.argv)>5 else []; n=3001 if best else 0
    while time.time()-T0<LIM:
        pop=[]
        while len(pop)<1200:
            s=init() if not best or random.random()<(.5 if n<3000 else .1) else mut(random.choice(best[:40])[1])
            if s and random.random()<.3: s=mut(s)
            if s and (p:=mk(s)): pop.append((s,p))
        r=prun([p for _,p in pop]); n+=1200
        for (s,p),x in zip(pop,r): best.append((x['score'],s,x,p))
        best.sort(key=lambda b:-b[0]); K=[];c={}
        for b in best:
            k=tuple((a[0]//30,a[1]//30) for a,_ in b[1][0]) if FREE else b[1][0]; c[k]=c.get(k,0)+1
            if c[k]<=(2 if FREE else 5): K.append(b)
        best=K[:150]; print(round(time.time()-T0),n,best[0][0],best[0][2]['same'],best[0][2]['clr'][:5],flush=True); pickle.dump(best,open(f'/tmp/w/pl2_{sys.argv[1]}.p','wb'))
    pickle.dump(best,open(f'/tmp/w/pl2_{sys.argv[1]}.p','wb')); print('evals',n)
    for b in best[:8]: print(b[0],b[2]['same'],b[2]['clr'][:5],b[1][0],[round(v) for v in b[1][1]],b[1][5]) if FREE else print(b[0],b[2]['same'],b[2]['clr'][:5],b[1][0],b[1][1],'eye',[round(v) for v in b[1][2]],{k:[round(v) for v in q[:2]] for k,q in stands(ST[b[1][0]][0],b[1][1]).items()})
