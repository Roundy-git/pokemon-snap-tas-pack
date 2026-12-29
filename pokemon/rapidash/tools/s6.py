from rs2 import *; import time
from multiprocessing import Pool
L.setshp.argtypes=[ct.c_double]; L.settp.argtypes=[ct.c_double]; T0=time.time(); B=[268,58,284,272,61,294]
CA={'idle':(1912,454),'w1':(1705,665),'w2':(1628,378),'r':(1610,379),'far':(2402,122),'w3':(2188,385),'near':(1663,1025)}
SE=[r for f in ('s3.p','s4.p','s5.p','s2.p') for r in pickle.load(open(f,'rb')) if r[2]==2]
def f(j):
    n,s=j; x,z=CA[n]; best=None; L.setsyn(3); pr(B[:3],B[3:]); L.setmind(60.); L.setbox(d_([x-2,x+2,z-2,z+2])); lo,hi=np.searchsorted(PR,1.70),np.searchsorted(PR,1.83)
    q=np.array(SE[s%len(SE)][4])
    for i in range(3): q[5+4*i]=min(max(q[5+4*i],B[i]),B[3+i])
    rng=np.random.RandomState(s); q[1]=rng.uniform(-1,.6) if s%2 else q[1]; q[17],q[18]=x,z; q[20]=max(q[20],0)
    for m in range(9):
        if time.time()-T0>50: break
        L.setshp(6.); L.settp([40.,8.,20.,5.][m%4]); q[17],q[18]=x,z; _,_,q=anneal(2,15,lo,hi,1200,s*50+m,q); L.setshp(0.); v,xx,w=score(2,q)
        if best is None or v>best[0]: best=(v,xx,2,15,q.copy(),n)
    return best
if __name__=='__main__':
    # only cart/aim and small index moves: grid ok() may reject f1 so it stays put
    J=[(n,s) for s in range(12) for n in sys.argv[2].split(',')]; R=[r for r in Pool(4).imap_unordered(f,J) if r]; R.sort(key=lambda r:-r[0]); pickle.dump(R,open(sys.argv[1],'wb')); print(len(R),len(J),'%.0f s'%(time.time()-T0)); D={}
    for r in R: D.setdefault(r[5],[]).append(round(r[0]))
    print(D); seen=set()
    for r in R:
        if r[5] not in seen: seen.add(r[5]); print(r[5],show(r[4],2))
