from zb import *; import time; from multiprocessing import Pool
# warm evolution: c3 dip rate secs out in1 in2..
DM,RT,SEC,OUT=float(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3]),sys.argv[4]; INS=sys.argv[5:]
import os
L.setzoff(float(os.environ.get('ZO','0'))); L.setmask(*[float(x) for x in os.environ.get('MASK','1,1,1').split(',')]); L.setdip(DM); L.setrate(RT); L.setgap(float(os.environ.get('G1','4')),8); L.setlim(0,len(RAIL)-1)
S=sorted(sum([pickle.load(open(i,'rb')) for i in INS],[]),key=lambda r:-r[0])
def f(k):
    t=time.time(); rng=np.random.default_rng(k+77); P=[(anneal(r[2],1,1,r[3])[0:2]+(r[2],r[3])) for r in S[k::4][:8]]
    while time.time()-t<SEC:
        i=int(len(P)*rng.random()**1.7); r=P[i]; q=r[3].copy(); d=rng.normal()*25
        if rng.random()<.5: q[:3]+=d
        if rng.random()<.5: q[7]+=rng.integers(-4,5)
        if rng.random()<.3: q[8:]=rng.uniform(0,max(DM,1e-9),3)
        v,x,q=anneal(r[2],6000,int(rng.integers(1e9)),q)
        if v>r[0] : P[i]=(v,x,r[2],q)
        elif v>P[-1][0]: P[-1]=(v,x,r[2],q)
        P.sort(key=lambda r:-r[0])
    return P
if __name__=='__main__':
    with Pool(4) as p: Q=sum(p.map(f,range(4)),[])
    Q.sort(key=lambda r:-r[0]); pickle.dump(Q,open(OUT,'wb'))
    from oracle import prun
    z=[photo(r[2],r[3]) for r in Q[:4]]; o=prun(z)
    for r,k in zip(Q[:4],o):
        q=r[3]; print(round(r[0]),r[1],'REAL',k['score'],k['clr'][:3],'main',r[2],'ages',q[:3].round().tolist(),'eye',eye(q).round().tolist(),'off',round(q[4]),'ph',int(q[7])%32,'dip',q[8:].round().tolist())
