# optimise yaw/pitch for fixed eyes. args tag file secs ; file: pickle list of (label, eye, t)
from fast import *; import time,shutil
from emu import Emu
tag,fn,TL=sys.argv[1],sys.argv[2],float(sys.argv[3]); C=pickle.load(open(fn,'rb')); random.seed(int(tag[1:]) if tag[1:].isdigit() else 1)
import dg
def ph(c,y,p):
    q=photo(3.9,.1,y,p,0,C[c][2]); E=C[c][1]; return setf(q,8,*E,E[0]+20*math.cos(p)*math.sin(y),E[1]+20*math.sin(p),E[2]+20*math.cos(p)*math.cos(y))
e=Emu('/tmp/w/snap.z64',tag); shutil.copy('/tmp/w/stub.st',e.R+'state/'); st={}; pop=[[] for _ in C]; ALL=[]; t0=time.time()
def gen():
    o=[]
    for _ in range(100):
        c=random.randrange(len(C)) if len(ALL)<600*min(len(C),3) or random.random()<.3 else max(random.sample(range(len(C)),min(3,len(C))),key=lambda i:max([x[0] for x in pop[i]] or [0]))
        if len(pop[c])<40 or random.random()<.08: o.append((c,math.atan2(1137-C[c][1][0],1462.78-C[c][1][2])-.0070+random.gauss(0,.002),random.choice([-.0066,.0156,-.062,random.uniform(-.07,.03)])+random.gauss(0,.001)))
        else:
            q=pop[c][int(len(pop[c])*random.random()**2)]; s=10**random.uniform(-2,0); o.append((c,q[1]+random.gauss(0,.005*s),q[2]+random.gauss(0,.008*s)))
    return o
def feed():
    st['c']=gen()
    for i,(c,y,p) in enumerate(st['c']): e.wr(0x80510000+i*0x3a0,ph(c,y,p))
    e.ww(0x8050000c,0); e.ww(0x80500008,0); e.ww(0x80500010,0); e.ww(0x80500004,100)
def cb(e):
    if e.f==5: e.load('stub.st')
    if e.f==12: feed()
    if e.f>12 and e.w(0x80500008)==100:
        for i,(c,y,p) in enumerate(st['c']):
            r=parse(e.rd(0x80680000+i*0x180,0x180)); v,s=val(r); v=.5*v+.5*r['score'] if r['score']>3000 else r['score']; pop[c].append((v,y,p,r['score'],r['same'])); ALL.append((r['score'],r['same'],c,y,p)); 
        for q in pop: q.sort(key=lambda x:-x[0]); del q[60:]
        if time.time()-t0>TL: e.stop()
        else: feed()
e.run(cb); pickle.dump(ALL,open(f'/tmp/w/az_{tag}.p','wb'))
for c in range(len(C)):
    a=sorted([x for x in ALL if x[2]==c],key=lambda x:-x[0]); print(tag,C[c][0],len(a),'best',a[0][0] if a else 0,sum(x[0]==a[0][0] for x in a),[round(v,4) for v in a[0][3:]] if a else 0)
