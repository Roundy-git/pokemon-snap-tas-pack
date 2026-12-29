import sys; A0=sys.argv[:]; sys.argv=['x','7','1']
from h2 import *
def go(a): r,m,s,it=a; return max(job((r,m,0,x,it))[0] for x in (1,2)),[job((r,m,0,s,it))][0][3]
if __name__=='__main__':
    k12s=eval(A0[1]); k23s=eval(A0[2]); ls=eval(A0[3]); qs=eval(A0[4]); m=int(A0[5]); it=int(A0[6])
    K=[(a,b,l,q) for a in k12s for b in k23s for l in ls for q in qs]
    with mp.Pool(4) as p: X=p.map(go,[(mk(q,l,a,b),m,1,it) for a,b,l,q in K],1)
    n=len(qs)
    for i in range(0,len(K),n): print(K[i][:3],[round(x[0]) for x in X[i:i+n]],flush=True)
    j=max(range(len(K)),key=lambda i:X[i][0]); print('best',K[j],round(X[j][0]),X[j][1].round(3).tolist())
