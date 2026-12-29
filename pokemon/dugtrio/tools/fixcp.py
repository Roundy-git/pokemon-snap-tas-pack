# best score with left/right position fixed. args seed secs cp mtlo mthi. islands over mt, any of the three Dugtrios in front
import dg; from dg import *; import time,shutil
from emu import Emu
sd=int(sys.argv[1]); TL=float(sys.argv[2]); CP=float(sys.argv[3]); lo,hi=float(sys.argv[4]),float(sys.argv[5]); random.seed(sd)
POS=[(1137,413,1463),(1334,429,1488),(1355.6,397,983)]; T=[1.95,3.25,4.55,5.85,7.15,8.45,9.75,11.05]
N=12; isl=[[] for _ in range(N)]; ALL=[]; st={}; t0=time.time(); e=Emu('/tmp/w/snap.z64','fx%d'%sd); shutil.copy('/tmp/w/stub.st',e.R+'state/')
def rnd(i):
    mt=lo+(hi-lo)*(i+random.random())/N; E=eye(mt,CP); q=POS[0] if random.random()<.8 else random.choice(POS); g=random.gauss
    d=math.hypot(q[0]-E[0],q[2]-E[2]); return (mt,CP,math.atan2(q[0]-E[0],q[2]-E[2])+g(0,.05),math.atan2(q[1]+60-E[1],d)+g(0,.05),0,random.choice(T))
def gen():
    o=[]; g=random.gauss
    for _ in range(100):
        i=random.randrange(N) if time.time()-t0<TL*.55 else max(random.sample(range(N),4),key=lambda j:isl[j][0][0] if isl[j] else 0)
        P=isl[i]
        if len(P)<30 or random.random()<.08: c=rnd(i)
        else:
            q=P[int(len(P)*random.random()**2)][1]; s=10**random.uniform(-2.2,0); c=(q[0]+g(0,.002*s),CP,q[2]+g(0,.03*s),q[3]+g(0,.03*s),0,q[5] if random.random()<.85 else random.choice(T))
        o.append((i,c))
    return o
def feed():
    st['c']=gen()
    for i,(_,c) in enumerate(st['c']): e.wr(0x80510000+i*0x3a0,photo(*c))
    e.ww(0x8050000c,0); e.ww(0x80500008,0); e.ww(0x80500010,0); e.ww(0x80500004,100)
def cb(e):
    if e.f==5: e.load('stub.st')
    if e.f==12: feed()
    if e.f>12 and e.w(0x80500008)==100:
        for i,(k,c) in enumerate(st['c']):
            r=parse(e.rd(0x80680000+i*0x180,0x180)); v,_=val(r); v=.6*v+.4*r['score'] if r['score']>3000 else r['score']; isl[k].append((v,c)); isl[k].sort(key=lambda x:-x[0]); del isl[k][50:]; ALL.append((r['score'],r['same'],c))
        if time.time()-t0>TL: e.stop()
        else: feed()
e.run(cb); pickle.dump(ALL,open('/tmp/w/fx%d.p'%sd,'wb'))
print('cp',CP,len(ALL)); 
for x in sorted(ALL,key=lambda x:-x[0])[:3]: print(x[0],x[1],[round(float(v),4) for v in x[2]])
D={}
for s,_,c in ALL: k=round(c[0],3); D[k]=max(D.get(k,0),s)
print(sorted([(v,k) for k,v in D.items()],reverse=True)[:8])
