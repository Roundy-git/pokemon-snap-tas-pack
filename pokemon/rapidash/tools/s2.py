from rs2 import *; import time
from multiprocessing import Pool
# s2.py out plo phi seeds it p1lo p1hi p3lo p3hi p2lo p2hi [seedfile rounds]
L.setshp.argtypes=[ct.c_double]; L.settp.argtypes=[ct.c_double]; A=sys.argv; TT0=time.time(); it=int(A[5]); B=list(map(float,A[6:12])); lo,hi=np.searchsorted(PR,float(A[2])),np.searchsorted(PR,float(A[3]))-1
def su(): L.setsyn(3); pr([B[0],B[4],B[2]],[B[1],B[5],B[3]]); L.setmind(60.); L.setbox(d_([1370,2890,0,1310]))
def f(j):
    a,s=j
    if time.time()-TT0>46: return None
    su(); L.setshp(8.); v,x,q=anneal(a,15,lo,hi,it,s); L.setshp(2.); v,x,q=anneal(a,15,lo,hi,it//2,s,q); L.setshp(0.); v,x,w=score(a,q); return v,x,a,15,q
def g(r):
    su(); a,q=r[2],np.array(r[4]); best=None
    for i in range(3): q[5+4*i]=min(max(q[5+4*i],[B[0],B[4],B[2]][i]),[B[1],B[5],B[3]][i])
    for n in range(int(A[13])):
        if time.time()-TT0>50: break
        L.setshp(6.); L.settp([25.,8.,15.,5.][n%4]); _,_,q=anneal(a,15,lo,hi,1500,int(TT0)%10000+n,q); L.setshp(0.); v,x,w=score(a,q)
        if best is None or v>best[0]: best=(v,x,a,15,q.copy())
    return best
if __name__=='__main__':
    if len(A)>12: J=[r for fn in A[12].split(',') for r in pickle.load(open(fn,'rb'))]; J.sort(key=lambda r:-r[0]); J=J[:32]; h=g
    else: J=[(a,s) for s in range(int(A[4])) for a in (2,0,2)]; J=[(a,2*i+int(TT0)%1000*1000) for i,(a,_) in enumerate(J)]; h=f
    R=[r for r in Pool(4).imap_unordered(h,J) if r]; R.sort(key=lambda r:-r[0]); pickle.dump(R,open(A[1],'wb')); print(len(R),len(J),'%.0f s'%(time.time()-TT0),[round(r[0]) for r in R[:12]])
    for r in R[:3]: print(show(r[4],r[2]))
