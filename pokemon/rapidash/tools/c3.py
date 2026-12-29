from rs import *; import time
from multiprocessing import Pool
L.setshp.argtypes=[ct.c_double]
# args: use out mains plo phi seeds iters shape
use=int(sys.argv[1],2); lo=float(sys.argv[4]); hi=float(sys.argv[5]); it=int(sys.argv[7]); sh=float(sys.argv[8]); T0=time.time(); LIM=50
def f(j):
    a,s=j
    if time.time()-T0>LIM: return None
    L.setmind(60.); L.setbox(d_([1370,2890,0,1310])); L.setshp(sh)
    v,x,q=anneal(a,use,np.searchsorted(PR,lo),np.searchsorted(PR,hi)-1,it,s); L.setshp(sh/4); v,x,q=anneal(a,use,np.searchsorted(PR,lo),np.searchsorted(PR,hi)-1,it//2,s,q); L.setshp(0); v,x,w=score(a,q); return v,x,a,use,q
P2=float(sys.argv[9]) if len(sys.argv)>9 else 57
pr([0,P2,0],[len(p)-1 for p in PATH])
if __name__=="__main__":
    J=[(int(a),s) for s in range(int(sys.argv[6])) for a in sys.argv[3]]
    R=[r for r in Pool(4).imap_unordered(f,J) if r]; R.sort(key=lambda r:-r[0]); pickle.dump(R,open(sys.argv[2],'wb'))
    print(len(R),len(J),'%.0f s'%(time.time()-T0),[round(r[0]) for r in R[:15]]); print(show(R[0][4],R[0][2])); print(show(R[1][4],R[1][2]))
