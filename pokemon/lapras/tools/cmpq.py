from opt import *; import numpy as np
rnd=random.Random(3); C={'tas':(5.811,100,106,103),'ours':(5.796,100.5,100.5,111.5),'ours+.01':(5.806,100.5,100.5,111.5),'a':(5.806,100.5,106,103),'b':(5.825,101,106,103),'c':(5.796,97,106,103),'d':(5.811,104,110,100),'e':(5.796,100.5,110,111)}
Q=[];K=[]
for n,c in C.items():
    for _ in range(200): Q.append(make([c[0],rnd.uniform(-.03,.05),rnd.uniform(-.06,.05),*c[1:]])); K.append(n)
R=prun(Q,n=4)
for n in C:
    v=[r for r,k in zip(R,K) if k==n and r['score']>3000]; print(n,C[n],len(v),'mean',round(np.mean([r['score'] for r in v])),'max',max(r['score'] for r in v),'same',round(np.mean([r['same'] for r in v])),[round(np.mean([r['clr'][i] for r in v])) for i in range(3)],[round(np.mean([r['tot'][i] for r in v])) for i in range(3)])
