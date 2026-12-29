# search around the 4910 spots in all five dimensions with the real scorer. args seed secs
import dg; from dg import *; import time,shutil
from emu import Emu
sd=int(sys.argv[1]); TL=float(sys.argv[2]); random.seed(sd)
S=[(3.90877,.1005,2.2745,.0157),(3.90877,.1005,2.2748,-.0064),(3.90825,.1013,2.2712,-.007),(3.90884,.1005,2.2754,-.0066),(3.9068,.0864,2.2679,-.1048),(3.9084,.1,2.2737,-.062),(3.9087,.125,2.2502,-.0794)]
T=[4.55,5.85,7.15,8.45,9.75,11.05]
pop={t:[] for t in T}; ALL=[]; t0=time.time(); st={}
e=Emu('/tmp/w/snap.z64','n%d'%sd); shutil.copy('/tmp/w/stub.st',e.R+'state/')
def gen():
    o=[]
    for _ in range(100):
        t=random.choice(T); P=pop[t]
        if len(P)<60 or random.random()<.1: q=random.choice(S); s=1
        else: q=P[int(len(P)*random.random()**2)][1]; s=10**random.uniform(-2,0)
        g=random.gauss; dm=g(0,.0006*s); dc=g(0,.008*s)
        o.append((q[0]+dm,min(1,max(0,q[1]+dc)),q[2]-1.1*dc+g(0,.004*s),max(-.115,min(.03,q[3]+g(0,.015*s))),0,t))
    return o
def feed():
    st['c']=gen()
    for i,c in enumerate(st['c']): e.wr(0x80510000+i*0x3a0,photo(*c))
    e.ww(0x8050000c,0); e.ww(0x80500008,0); e.ww(0x80500010,0); e.ww(0x80500004,100)
def cb(e):
    if e.f==5: e.load('stub.st')
    if e.f==12: feed()
    if e.f>12 and e.w(0x80500008)==100:
        for i,c in enumerate(st['c']):
            r=parse(e.rd(0x80680000+i*0x180,0x180)); v,_=val(r); v=.5*v+.5*r['score']; pop[c[5]].append((v,c)); ALL.append((r['score'],r['same'],c))
        for t in T: pop[t].sort(key=lambda x:-x[0]); del pop[t][120:]
        if time.time()-t0>TL: e.stop()
        else: feed()
e.run(cb); pickle.dump(ALL,open('/tmp/w/near%d.p'%sd,'wb'))
for t in T:
    a=sorted([x for x in ALL if x[2][5]==t],key=lambda x:-x[0]); print(sd,t,len(a),a[0][0],sum(x[0]==a[0][0] for x in a),a[0][1],[round(v,5) for v in a[0][2]])
