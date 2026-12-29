from ks import *; from oracle import *; import sys,time
rng=np.random.default_rng(int(sys.argv[1])); Q,R=pickle.load(open(sys.argv[2],'rb')); secs=float(sys.argv[3]); Tl,Th=float(sys.argv[4]),float(sys.argv[5])
def val(a,q):
    if a['score']<3500: return a['score']
    f=lambda n:.2+.8*(min(n,768)-4)/764 if n>=4 else 0
    s=[1000*f(c)*min(1,c/t) if t>0 else 0 for c,t in zip(a['clr'][:6],a['tot'][:6])]; return 2000+2*s[0]+sum(s[1:])
P=[(a['score'],val(a,q),q) for q,a in zip(Q,R) if Tl<=q[4]<=Th]; t=time.time(); n=0
while time.time()-t<secs:
    P.sort(key=lambda x:-(x[0]*.5+x[1])); P=P[:40]; N=[]
    for _ in range(1600):
        q=P[min(len(P)-1,int(rng.exponential(10)))][2].copy(); k=10**(-1.5*rng.random())
        for i,s in enumerate((.002,.02,.02,.02,3)):
            if rng.random()<.5: q[i]+=s*k*rng.normal()
        q[1]=min(1,max(0,q[1])); q[4]=min(Th,max(Tl,q[4]))
        for i in(0,2,3,4):
            if rng.random()<.2: q[5+i]=min(400,max(0,q[5+i]+80*k*rng.normal()))
        N.append(q)
    r=prun([photo(3,q) for q in N]); n+=len(N); P+=[(a['score'],val(a,q),q) for q,a in zip(N,r)]; b=max(P,key=lambda x:x[:2]); print(n,b[0],round(b[1],1),flush=True)
P.sort(key=lambda x:-x[0]); pickle.dump(P[:200],open(sys.argv[6],'wb'))
for s,v,q in P[:6]: print(s,round(v),'T%d'%q[4],q[:4].round(4),'s',q[5:].round(),'y',[round(h(i,q[5+i],int(q[4]+.5))[0]) for i in(0,2,3,4)])
