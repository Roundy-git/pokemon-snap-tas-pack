from T import *
# does anything let the cart gain on a Cloyster's flight? compare cart q with #3's path position (measured by its own anim/pos), not T
w=int(sys.argv[1]); g=G('w%d'%w,110); N='C3_106_161_116'; RT=pickle.load(open('trk_C3_106_175_102_0_0.p','rb'))
P3=[r['m'][3][:3] for r in RT]
def run(name,seq,n=75):
    g.load(N); g.ev=dict(pickle.load(open('st/%s.p'%N,'rb'))[2]); q0=g.q()[0]; i=0
    for b,c in seq:
        for _ in range(c): g.step(b)
    for _ in range(n): g.step('R')
    m=mon(g,3); 
    if m is None: print(name,'no #3',g.T,g.q()); return
    ks=np.array(P3); p=np.array([m['x'],m['y'],m['z']]); d=np.linalg.norm(ks-p,axis=1); j=int(d.argmin()); a=ks[j]; frac=0
    # distance still on the way
    q=g.q()[0]; rq=np.array([r['q'] for r in RT]); jq=float(np.interp(q,rq,np.arange(len(rq))))
    kT=np.array([r['T'] for r in RT])-RT[0]['T']; print('%-22s T %d q %.4f (ride step %.2f) flight step %d d%.1f => cart ahead by %.2f'%(name,g.T,q,jq,j,d[j],np.interp(jq,np.arange(len(kT)),kT)-kT[j]),flush=True)
import numpy as np
S={0:[('plain',[]),('pause 1',[('R',5),('Start',1),('',20),('Start',1),('',6)]),('pause 2',[('R',5),('Start',1),('',20),('Start',1),('',8),('Start',1),('',20),('Start',1),('',6)]),('zoom R',[('R',5),('Z R',40)])],
1:[('photo',[('R',5),('Z R',12),('Z A R',2),('Z R',20)]),('photo x3',[('R',5),('Z R',12)]+[('Z A R',2),('Z R',14)]*3),('pause hold R',[('R',5),('Start R',1),('R',20),('Start R',1),('R',6)])],
2:[('apple',[('R',5),('R A',1),('R',30)]),('flute',[('R',5),('R C_Down',1),('R',30)]),('R mash',[('R',1),('',1)]*20),('C_Up',[('R',5),('R C_Up',1),('R',40)])]}
for n,s in S[w]: run(n,s)
g.e.close()
