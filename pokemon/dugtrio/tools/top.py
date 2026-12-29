# push past 4910: evolve on a smooth score that rewards size and both back Dugtrios. args seed secs
import dg; from dg import *; import time,shutil
from emu import Emu
sd=int(sys.argv[1]); TL=float(sys.argv[2]); random.seed(sd+100)
S=[(3.90877,.1005,2.2745,.0157),(3.90877,.1005,2.2748,-.0064),(3.90825,.1013,2.27121,-.0069),(3.9068,.0864,2.2679,-.1048),(3.9084,.1,2.2737,-.062),(3.9085,.1,2.274,-.0397),(3.90785,.10368,2.27027,-.00968),(3.90798,.0971,2.26634,-.0872)]
T={1:[4.55,5.85],2:[5.85],3:[5.85,7.15],4:[3.25,8.45,9.75,11.05]}[sd]
def fr(c,t): return c/t if t else 0
def sm(r):
    a,b,c=[r['clr'][i] for i in(0,3,4)] if 0 else (r['clr'][0],0,0); return r['score']
pop=[]; ALL=[]; t0=time.time(); st={}; e=Emu('/tmp/w/snap.z64','tp%d'%sd); shutil.copy('/tmp/w/stub.st',e.R+'state/')
def gen():
    o=[]; g=random.gauss
    for _ in range(100):
        t=random.choice(T)
        if len(pop)<200 or random.random()<.05: q=random.choice(S); s=.6
        else: q=pop[int(len(pop)*random.random()**2)][1]; s=10**random.uniform(-2.3,-.2); t=q[5] if random.random()<.9 else t
        dc=g(0,.008*s); dm=g(0,.0006*s)
        o.append((q[0]+dm,min(1,max(0,q[1]+dc)),q[2]-1.1*dc-4.2*dm*0+g(0,.004*s),max(-.115,min(.03,q[3]+g(0,.012*s))),0,t))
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
            r=parse(e.rd(0x80680000+i*0x180,0x180)); v,_=val(r); v=.7*v+.3*r['score']; pop.append((v,c)); ALL.append((r['score'],r['same'],round(v,1),c))
        pop.sort(key=lambda x:-x[0]); del pop[250:]
        if time.time()-t0>TL: e.stop()
        else: feed()
e.run(cb); pickle.dump(ALL,open('/tmp/w/top%d.p'%sd,'wb'))
import collections
print(len(ALL),sorted(collections.Counter(x[0] for x in ALL).items())[-4:]); 
for x in sorted(ALL,key=lambda x:(-x[0],-x[2]))[:4]: print(x)
print('smooth best',max(ALL,key=lambda x:x[2]))
