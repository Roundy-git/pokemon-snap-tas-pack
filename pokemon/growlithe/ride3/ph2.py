# ph2.py tag [secs] : aim plans played by step number (late reads tolerated), photo at 3 moments, game's own score
from feed import *; from aim import seq
from score import prun
tag=sys.argv[1]; SEC=float(sys.argv[2]) if len(sys.argv)>2 else 85; back,R=pickle.load(open('aim_%s.p'%tag,'rb')); w=wb(open('st/w_%s.wb'%tag,'rb').read()); g=G('pq'+tag,115); PH=[]; t0=time.time(); g.load(tag)
for k in sorted(range(len(R)),key=lambda k:-R[k][0][0]):
  S=seq(R[k][0][1],back)
  for ld in (0,1):   # read the plan 0 or 1 step ahead
    if time.time()-t0>SEC: break
    g.load(tag); a=g.z.t; n0=len(g.inp)
    while g.z.t-a<back-2 and len(g.inp)-n0<back+40: u=S[min(len(S)-1,g.z.t-a+ld)]; g.step(bn(u[0]),u[1],u[2])
    g.save(tag+'_y'); ni=len(g.inp); seen=set()
    for wt in (1,2,3,4):
        g.load(tag+'_y'); del g.inp[ni:]
        for _ in range(wt): g.step('Z')
        g.step('A Z')
        for _ in range(8): g.step('Z')
        b=bytes(g.e.rd(0x800B0598,0x3a0))
        if b not in seen: seen.add(b); PH.append((b,list(g.inp),k,ld,wt))
g.e.close(); Q=prun([p[0] for p in PH],n=2); X=sorted(zip(Q,PH),key=lambda x:-x[0]['score']); pickle.dump([p for q,p in X],open('PH_%s.p'%tag,'wb')); print(len(X))
for q,p in X[:6]: print(p[2:],q['score'],q.get('same'),q['clr'][:3],q['tot'][:3])
