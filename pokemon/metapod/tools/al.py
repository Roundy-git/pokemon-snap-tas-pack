from base import *
inp,lg=pickle.load(open('B3.p','rb')); co=course('river'); F=lg[0]; print(F); print(lg[40])
i0=next(i for i,(n,c) in enumerate(lg) if c['p']>0); print('first move',lg[i0-1:i0+2])
best=[]
T=[c['T'] for n,c in lg]
D={c['T']:c for n,c in lg}; ts=sorted(D)
for w in range(0,240):
    z=co.start(w); 
    for k in range(60): co.step(z,0x10,0,0)
    best.append((w,z.m,z.eye[1]))
c=min((x for x in D.values()),key=lambda x:abs(x['p']-best[0][1])+9*x['blk']); print(c['T'],c['p'],best[0][1],c['eye']); print(sorted(best,key=lambda b:abs(b[2]-c['eye'][1]))[:4])
