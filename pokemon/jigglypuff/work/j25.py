import sys; me=int(sys.argv[1]); ST=sys.argv[4]; SEC=float(sys.argv[2]); npl=int(sys.argv[3]); sys.argv=['x']
from jp import *
sys.path.insert(0,'/srv/bz/score'); from score import prun
bn=lambda k:' '.join(n for n,b in (('A',0x8000),('C_Left',2),('C_Right',1),('Z',0x2000),('R',0x10)) if k&b)
sel=pickle.load(open('st/sel_%s.p'%ST,'rb')); PN=sel and len(sel[0][2]); sel=sel[:npl]; PH=[]; g=JG('ph'+ST[2:].replace('.',''),SEC+15); t0=time.time()
for k,(p,v,S) in enumerate(sel):
    if time.time()-t0>SEC: break
    g.load(ST); a=g.z.t; n0=len(g.inp)
    while g.z.t-a<PN-3 and len(g.inp)-n0<PN+20: u=S[min(len(S)-1,g.z.t-a)]; g.step(bn(u[0]),u[1],u[2])
    T1=(g.T(),g.z.m); g.save('y_'+ST); ni=len(g.inp); seen=set()
    for wt in (1,2,3):
        g.load('y_'+ST); del g.inp[ni:]
        for _ in range(wt): g.step('Z')
        g.step('A Z')
        for _ in range(8): g.step('Z')
        b=bytes(g.e.rd(0x800B0598,0x3a0))
        if b not in seen: seen.add(b); PH.append((b,list(g.inp),p,v,wt,T1))
g.e.close(); R=prun([p[0] for p in PH],n=1); X=sorted(zip(R,PH),key=lambda x:-x[0]['score']); pickle.dump([(q['score'],p) for q,p in X],open('st/PX%d_%s.p'%(me,ST),'wb')); print(len(X))
for q,p in X[:8]: print(q['score'],q['clr'][:3],q['tot'][:3],p[2:])
