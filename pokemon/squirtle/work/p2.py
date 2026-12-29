from p1 import *
import glob
def h(sd):
    P=PL[sd%len(PL)]; n=len(P); a=(Act*16)(*[Act(*x) for x in P]); l=np.zeros((5,3),np.float32); o=W3(); v=VL.an1(co.c,C.byref(w0),n,C.c_double(SEC),C.c_ulonglong(sd),fl((40,120)[sd%2]),fl(-630),fl(4330),a,1,l.ctypes.data_as(C.c_void_p),C.byref(o)); return v,[AT(x) for x in a[:n]],l.round().tolist(),o.step,o.c.blk+o.c.m
if __name__=='__main__':
    PL=[]
    Q=[q for f in glob.glob('P1_*.p')+glob.glob('P2_*.p') for q in pickle.load(open(f,'rb')) if sum(x[0]!=0 and x[0]>-960 for x in q[2])>=4]; Q.sort(key=lambda q:-q[0]-0); PL=[q[1] for q in Q[:4]]; print(len(Q))
    with ProcessPoolExecutor(4) as ex: Q=sorted(ex.map(h,range(S0,S0+8)),key=lambda q:-q[0])
    for q in Q[:8]: print(round(q[0]),'end step',q[3],'m %.3f'%q[4],[(NMN[i],int(x[0]),int(x[1])-4000,int(x[2])) for i,x in enumerate(q[2]) if x[0]]); 
    print(Q[0][1]); pickle.dump(Q,open('P2_%d.p'%S0,'wb'))
