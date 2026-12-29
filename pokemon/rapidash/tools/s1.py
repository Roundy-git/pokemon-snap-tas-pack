from rs2 import *; import time
from multiprocessing import Pool
# s1.py out plo phi T0 T1 seeds it p2lo p2hi
L.setshp.argtypes=[ct.c_double]; plo,phi=float(sys.argv[2]),float(sys.argv[3]); TT0=time.time(); it=int(sys.argv[7])
def f(j):
    T,a,s=j
    if time.time()-TT0>50: return None
    L.setsyn(2); pr([T,float(sys.argv[8]),T],[T+.01,float(sys.argv[9]),T+.01]); L.setmind(60.); L.setbox(d_([1370,2890,0,1310])); lo,hi=np.searchsorted(PR,plo),np.searchsorted(PR,phi)-1
    L.setshp(8.); v,x,q=anneal(a,15,lo,hi,it,s); L.setshp(2.); v,x,q=anneal(a,15,lo,hi,it//2,s,q); L.setshp(0.); v,x,w=score(a,q); return v,x,a,15,q,T
if __name__=='__main__':
    J=[(T,a,s) for s in range(int(sys.argv[6])) for T in range(int(sys.argv[4]),int(sys.argv[5]),5) for a in (0,1,2)]
    R=[r for r in Pool(4).imap_unordered(f,J) if r]; R.sort(key=lambda r:-r[0]); pickle.dump(R,open(sys.argv[1],'wb')); print(len(R),len(J),'%.0f s'%(time.time()-TT0))
    B={}
    for r in R: B.setdefault((r[5],r[2]),round(r[0]))
    print(sorted(B.items(),key=lambda v:-v[1])[:20])
    for r in R[:3]: print(show(r[4],r[2]))
