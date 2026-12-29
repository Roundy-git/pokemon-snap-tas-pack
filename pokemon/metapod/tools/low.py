import sys,pickle; from pol import *; from real import rec,prun
t0=time.time(); rng=random.Random(8); mode=sys.argv[1]
b=open('/srv/work/mv/p4840.bin','rb').read(); G=pickle.load(open('/srv/work/GC.p','rb'))
T=[]
for z in G[:30]:
    x=dict(z[3]); T.append((4700,x,[('L',31),('L',24),('L',34),('F',142)] if mode=='low' else [('L',17),('F',26),('L',36),('F',142)]))
types=[q[0] for q in T[0][2]]; S=[]
while time.time()-t0<62:
    C=[]; t1=time.time()
    while len(C)<130 and time.time()-t1<9:
        _,x,Q=rng.choice(T[:20]); z=dict(x); z['Q']=list(Q)
        for _ in range(rng.choice([1,2,3])):
            y=st(z,rng,rng.choice([2,8,25,60]))
            if [q[0] for q in y['Q']]==types: z=y
        v=evz(z)
        if v>=4680: C.append((v,full(z),z['Q']))
    if not C: continue
    S+=[(q['score'],c[1],c[2],q['clr'][:4],q['tot'][:4]) for q,c in zip(prun([rec(c[1]) for c in C],n=1),C)]; S.sort(key=lambda s:-s[0]); T=[s[:3] for s in S]
    print(mode,int(time.time()-t0),len(S),S[0][0],S[0][2:],'eye',[round(float(v)) for v in eye(S[0][1]['m'],S[0][1]['cp'],S[0][1]['y'])],flush=True)
pickle.dump(S[:50],open(f'/srv/work/low_{mode}.p','wb'))
