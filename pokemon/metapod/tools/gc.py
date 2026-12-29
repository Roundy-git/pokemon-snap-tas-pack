import sys,glob,pickle; from pol import *; from real import rec,prun
t0=time.time(); rng=random.Random(5); C=[]
for f in glob.glob('/srv/work/P_*.p'): C+=pickle.load(open(f,'rb'))
C=[(x,Q) for v,x,Q in C]
def ok(x): e=eye(x['m'],x['cp'],x['y']); return math.hypot(e[0]-P[3][0],e[2]-P[3][1])>60
R=[]; rn=0
while True:
    r=prun([rec(x) for x,Q in C]); rn+=1; R+=[(q['score'],q['same'],i,x,Q,q) for i,((x,Q),q) in enumerate(zip(C,r))]; R.sort(key=lambda z:(-z[0],-sum(z[5]['clr'][:3])))
    print(rn,int(time.time()-t0),len(R),[z[0] for z in R[:8]],flush=True)
    if time.time()-t0>78: break
    C=[]; top=R[:25]
    while len(C)<700:
        z=dict(rng.choice(top)[3]); z['Q']=rng.choice([t for t in top if t[3]['m']==z['m']])[4]
        for _ in range(rng.choice([1,1,2])): z=st(z,rng,rng.choice([2,8,20]))
        if evz(z)>=4840: C.append((full(z),z['Q']))
        if time.time()-t0>85: break
pickle.dump(R[:200],open('/srv/work/GC.p','wb'))
for z in R[:6]:
    x=z[3]; e=eye(x['m'],x['cp'],x['y']); print(z[0],z[1],'eye',[round(float(v)) for v in e],'pit%.1f'%math.degrees(x['p']),'m%.4f cp%.2f'%(x['m'],x['cp']),z[5]['clr'][:4],z[5]['tot'][:4],z[4])
