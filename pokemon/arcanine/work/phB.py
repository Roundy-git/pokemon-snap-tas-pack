# phA.py tag nplans : play aim plans in the game, take photos, score with the game's own scorer
import sys; sys.path[:0]=['/srv/ga','/srv/arc']
from feed import *; from seqA import seq; from score import prun
tag=sys.argv[1]; a_,b_=map(int,sys.argv[2].split(':')); R=pickle.load(open('aim_%s.p'%tag,'rb'))[a_:b_]; SEC=float(sys.argv[3]) if len(sys.argv)>3 else 90; g=G('pq'+tag+str(a_),115); PH=[]; t0=time.time()
for k in range(len(R)):
  T=R[k][1]; S=seq(R[k][0][1],T)
  for l in (0,):
    if time.time()-t0>SEC: break
    g.load(tag); a=g.z.t; n0=len(g.inp)
    while g.z.t-a<T-3 and len(g.inp)-n0<T+40: u=S[min(len(S)-1,g.z.t-a+l)]; g.step(bn(u[0]),u[1],u[2])
    g.save(tag+'_y%d'%a_); ni=len(g.inp); seen=set()
    for wt in (2,3,4):
        g.load(tag+'_y%d'%a_); del g.inp[ni:]
        for _ in range(wt): g.step('Z')
        g.step('A Z')
        for _ in range(8): g.step('Z')
        b=bytes(g.e.rd(0x800B0598,0x3a0))
        if b not in seen: seen.add(b); PH.append((b,list(g.inp),k,l,wt))
g.e.close(); Q=prun([p[0] for p in PH],n=2); X=sorted(zip(Q,PH),key=lambda x:-x[0]['score']); pickle.dump([(p,q) for q,p in X],open('PH_%s_%d.p'%(tag,a_),'wb')); print(tag,len(X))
for q,p in X[:7]: print(p[2:],'T',R[p[2]][1],'sim',round(R[p[2]][0][0]),'REAL',q['score'],q.get('same'),q['clr'][:3],q['tot'][:3])
