# refine: mmr.py seed secs "[combos]" files: long anneals from the best starts of each combo
from mm import *
sd,sec=int(sys.argv[1]),float(sys.argv[2]); CO=eval(sys.argv[3]); rng=np.random.RandomState(sd+100); H={}
for f in sys.argv[4].split(','):
    for k,v in pickle.load(open(f,'rb')).items(): H.setdefault(k,[]).extend(v)
T0=time.time(); O={}; j=0
def anneal(B,N=700,T=45):
    C=B
    for n in range(N):
        tt,K,p,la,a=C[1]; k=10**(-1.6*rng.rand()-.2); tt=list(tt)
        for i in range(3):
            if rng.rand()<.4: tt[i]=mut(rng,tt[i],k)
        if rng.rand()<.35: K+=int(round(20*k*rng.randn()))
        if rng.rand()<.2: s=int(round(20*k*rng.randn())); K+=s; tt=[(t[0],t[1]+s,t[2]+s,t[3]) for t in tt]
        if rng.rand()<.5: p+=.04*k*rng.randn()
        if rng.rand()<.4: la=float(np.clip(la+.5*k*rng.randn(),-.9,.95))
        tt=[(t[0],max(59,t[1]) if i==1 else max(60,t[1]),t[2],t[3]) for i,t in enumerate(tt)]
        c=[tt,K,p,la,a]; v=val(c,7)
        if v>C[0] or rng.rand()<math.exp((v-C[0])/(T*(1-n/N)+1)): C=(v,c)
        if v>B[0]: B=(v,c)
    return B
while time.time()-T0<sec:
    co=CO[j%len(CO)]; h=sorted(H.get(co,[]),key=lambda t:-t[0]); r=None
    if h and rng.rand()<.65: r=h[min(len(h)-1,int(3*rng.rand()))]
    else:
        for _ in range(3): 
            r2=run(co,rng,N=100,n0=60)
            if r2 and (r is None or r2[0]>r[0]): r=r2
    j+=1
    if r: r=anneal(r); O.setdefault(co,[]).append(r)
pickle.dump(O,open('mmr_%d.p'%sd,'wb')); print(j,'runs')
for (v,c),n in sorted([(max(h,key=lambda t:t[0]),len(h)) for h in O.values()],key=lambda t:-t[0][0]): print(n,show(v,c))
