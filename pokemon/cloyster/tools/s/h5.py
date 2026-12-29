import sys,os; os.environ['LIB']='sim4.so'; A0=sys.argv[:]; sys.argv=['x','7','1']
from h2 import *
import oracle
def go(a): r,m,g,s,it=a; return job((r,m,g,s,it))
def vv(k,x):
    q,l,k12,k23=k; r=mk(*k); k3=round(np.interp(q,4.3+.0025*np.arange(261),A[:,int(round(l*20)),20])); b=x[3]; ks=[int(round(k3+k23+k12)),int(round(k3+k23)),int(round(k3))]
    return np.array([q,l,114,b[0],b[1],*ks,*[ks[i]*math.pi/60+b[2+i]*math.pi/30 for i in range(3)]])
if __name__=='__main__':
    k12s,k23s,ls,qs,MG=[eval(x) for x in A0[1:6]]; it=int(A0[6]); ns=int(A0[7])
    K=[(q,l,a,b) for a in k12s for b in k23s for l in ls for q in qs]
    J=[(k,m,g,s) for k in K for m,g in MG for s in range(1,ns+1)]
    with mp.Pool(4) as p: X=p.map(go,[(mk(*k),m,g,s,it) for k,m,g,s in J],1)
    G=oracle.prun([photo(vv(j[0],x)) for j,x in zip(J,X)])
    T={}
    for j,x,r in zip(J,X,G): T.setdefault(j[:3],[]).append((r['score'],round(x[0]),r['clr'][:3],x[3].round(2).tolist()))
    for k in sorted(T,key=lambda k:-max(T[k])[0])[:12]: print(k,max(T[k]))
