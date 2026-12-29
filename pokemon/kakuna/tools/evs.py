# real-scorer search with the drop state fixed. args seed secs out
from ks import *; from oracle import *; import sys,time
rng=np.random.default_rng(int(sys.argv[1])); S=eval(sys.argv[4]); secs=float(sys.argv[2])
B=[p[2] for p in pickle.load(open('ev1.p','rb'))[:80]]
f=lambda n:.2+.8*(min(n,768)-4)/764 if n>=4 else 0
def val(a):
    if a['score']<3500: return a['score']
    s=[1000*f(c)*min(1,c/t) if t>0 else 0 for c,t in zip(a['clr'][:6],a['tot'][:6])]; return 2000+2*s[0]+sum(s[1:])
P=[]; t=time.time(); g=0
while time.time()-t<secs:
    N=[]
    for _ in range(1500):
        if g==0: q=B[rng.integers(len(B))].copy(); q[5:]=S; k=1
        else: q=P[min(len(P)-1,int(rng.exponential(12)))][2].copy(); k=10**(-1.5*rng.random())
        for i,s in enumerate((.002,.01,.025,.025,3)):
            if rng.random()<.5: q[i]+=s*k*rng.normal()
        q[1]=min(1,max(.9,q[1])); q[4]=min(196,max(164,round(q[4]))); N.append(q)
    r=prun([photo(3,q) for q in N]); P+=[(a['score'],val(a),q) for q,a in zip(N,r)]; P.sort(key=lambda x:-(x[0]*.3+x[1])); P=P[:60]; g+=1
P.sort(key=lambda x:(-x[0],-x[1])); pickle.dump(P,open(sys.argv[3],'wb')); print(g)
for s,v,q in P[:8]: print(s,round(v),'T%d'%q[4],q[:4].round(4))
