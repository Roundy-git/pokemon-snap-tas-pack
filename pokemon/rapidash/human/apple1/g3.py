import sys; A=sys.argv; sys.argv=['x']
import pickle,time
from gsc import *
i,n=int(A[1]),int(A[2]); L=[]
for s in (1,2,3,4): L+=pickle.load(open('t3_%d.p'%s,'rb'))[:16]
S={}
for v,x in L: S.setdefault(tuple(int(q) for q in x[:4]),(v,x))
L=sorted(S.values(),key=lambda a:-a[0])[:27]
# G wants (TM,TR,TL,IL,K,p,la)
C=[(int(K2-g_),int(K2),int(K2),55+int(g),int(K),p,la) for v,(g_,g,K2,K,p,la) in L]
if i==0: C=[(249,296,299,57,316,1.230,.189)]+C
C=C[i::n] if i else C[::n]
for c,x in zip(C,G(C,pits=(-.05,-.03,-.01),ny=6,dy=.012)): print(x,c[:5],'%.4f %.2f'%c[5:],flush=True)
