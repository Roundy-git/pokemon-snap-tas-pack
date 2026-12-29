from rs import *; import time
from multiprocessing import Pool
L.setshp.argtypes=[ct.c_double]; L.settp.argtypes=[ct.c_double]
# pol.py use out p2min plo phi shape files...
use=int(sys.argv[1],2); P2=float(sys.argv[3]); lo,hi=np.searchsorted(PR,float(sys.argv[4])),np.searchsorted(PR,float(sys.argv[5]))-1; sh=float(sys.argv[6]); T0=time.time(); pr([0,P2,0],[len(p)-1 for p in PATH]); L.setmind(60.); L.setbox(d_([1370,2890,0,1310]))
LIM=52
def f(r):
    v,x,a,u,q=r; q=np.array(q); s=int(T0*10)%100000; best=None
    for i in range(5):
        if use>>i&1 and q[8+4*i]<0: q[8+4*i]=A0[5]+20; q[5+4*i:8+4*i]=([1800,600,0] if i==3 else [3427.05,261.99,0])
    n=0; q[5+4]=max(q[9],P2)
    while time.time()-T0<LIM:
        L.setshp(sh); L.settp([25.,8.,15.,5.][n%4]); _,_,q=anneal(a,use,lo,hi,1500,s+n,q); L.setshp(0); v,x,w=score(a,q); n+=1
        if best is None or v>best[0]: best=(v,x,a,use,q.copy())
        if n>=int(sys.argv[7]): break
    return best
if __name__=='__main__':
    R=[]
    for fn in sys.argv[8:]: R+=pickle.load(open(fn,'rb'))
    S=[];
    for r in sorted(R,key=lambda r:-r[0]):
        P=[pos(r[4],i)[:3] for i in range(3)]
        if all(sum(np.abs(P[i]-p[i]).max()<60 for i in range(3))<3 for p in S for _ in (0,)): S.append(P); r and S and None; R2=globals().setdefault('R2',[]); R2.append(r)
    R2=[r for r in R2 if lo<=r[4][0]<=hi and r[4][5+4]>=0][:40]; print(len(R2))
    O=[o for o in Pool(4).imap_unordered(f,R2) if o]; O.sort(key=lambda r:-r[0]); pickle.dump(O,open(sys.argv[2],'wb')); print([round(o[0]) for o in O[:14]],'%.0f s'%(time.time()-T0)); print(show(O[0][4],O[0][2]))
