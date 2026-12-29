from rs import *
from re1 import gv
V=[(a/1000,b/1000) for a in range(-36,40,6) for b in range(-30,31,6)]
P=[pickle.load(open('X_%s.p'%t,'rb'))['photo'] for t in sys.argv[1:]]
r=score([view(p,gv(p)[0]+a,gv(p)[1]+b) for p in P for a,b in V])
for k,t in enumerate(sys.argv[1:]):
    q=r[k*len(V):(k+1)*len(V)]; I=sorted(range(len(V)),key=lambda i:-q[i]['score']); print(t,'real view',gv(P[k])[0]%6.2832,gv(P[k])[1],q[V.index((0,0))]['score'],[(q[i]['score'],V[i]) for i in I[:9]])
