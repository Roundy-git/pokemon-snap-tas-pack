# real-scorer climb around the 5250 family
from el import *; from emu import Emu; import time,shutil
sd=int(sys.argv[1]); TL=float(sys.argv[2]); random.seed(sd*13+1); e=Emu('/tmp/w/snap.z64','k%d'%sd); shutil.copy('/tmp/w/stub.st',e.R+'state/')
S=[]
for fn in('top6.p','top7.p'): S+=[(x,q[2]) for x,q in pickle.load(open('/tmp/w/'+fn,'rb')) if x['score']>=5240]
def fit(r):
    c,t=r['clr'],r['tot']
    if not c[0] or not c[2] or r['score']<3500: return -1e9
    A=min(1,c[0]/t[0]); D=min(1,c[2]/t[2]); return -6000*max(0,.995-A)*(1)-800*max(0,.9943-D)+c[2]+.3*min(3,max(0,t[2]-c[2]))
P=[(fit(x),q) for x,q in S]; 
isl=lambda q:round(q[4]/6)
pop={}; ALL=[]; st={}; N=60; t0=time.time(); g=random.gauss
def add(v,q):
    p=pop.setdefault(isl(q),[]); p.append((v,q)); p.sort(key=lambda x:-x[0]); del p[25:]
for v,q in P: add(v,q)
def gen():
    o=[]
    ks=sorted(pop,key=lambda k:-pop[k][0][0])[:9]
    for _ in range(N):
        p=pop[random.choice(ks)]; q=list(p[int(len(p)*random.random()**1.5)][1]); s=10**random.uniform(-2,.2); dc=g(0,.05*s)
        q[0]+=g(0,.0015*s); q[1]=min(1,max(0,q[1]+dc)); q[2]+=g(0,.005*s)-.27*dc*(random.random()<.7); q[3]+=g(0,.015*s)
        if random.random()<.3: q[4]=min(269.6,q[4]+random.choice([-1.6,-.8,.8,1.6]))
        if random.random()<.15: q[5]=random.choice([135.2,136.,136.8])
        o.append(tuple(q))
    return o
def feed():
    st['c']=gen()
    for i,c in enumerate(st['c']): e.wr(0x80510000+i*0x3a0,photo(*c))
    e.ww(0x8050000c,0); e.ww(0x80500008,0); e.ww(0x80500010,0); e.ww(0x80500004,N)
def cb(e):
    if e.f==5: e.load('stub.st')
    if e.f==12: feed()
    if e.f>12 and e.w(0x80500008)==N:
        for i,c in enumerate(st['c']):
            r=parse(e.rd(0x80680000+i*0x180,0x180)); add(fit(r),c); ALL.append((r['score'],fit(r),c,r['clr'][:3],r['tot'][:3]))
        if time.time()-t0>TL: e.stop()
        else: feed()
e.run(cb); pickle.dump(ALL,open('/tmp/w/g8_%d.p'%sd,'wb')); print(len(ALL))
