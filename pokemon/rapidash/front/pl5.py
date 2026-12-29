import sys; A=sys.argv; sys.argv=['x',A[1]]
from pl3 import *; from pt import pattern
def g4(a): return a,pattern(cons((L[a[0]][0],L[a[0]][1],L[a[0]][2]),a[1],a[2]))
if __name__=='__main__':
    ks=eval(A[2]); ys=np.arange(*eval(A[3])); ps=np.arange(*eval(A[4])); J=[(k,y,p) for k in ks for y in ys for p in ps]; D={}
    for (k,y,p),q in Pool(4).imap_unordered(g4,J,chunksize=200):
        if q and 295<=q[1]<=300 and 247<=q[0]<=253 and q[3]<585: D.setdefault((q[0],q[1]),[]).append((k,round(y,3),round(p,3),q[4],q[2]))
    for k in sorted(D): v=D[k]; print(k,len(v),v[::max(1,len(v)//4)][:4])
