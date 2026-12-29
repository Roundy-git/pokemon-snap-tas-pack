from sq import *
from concurrent.futures import ProcessPoolExecutor
VL.an1.restype=fl
w0=world(co.start(SW)); run(w0,300)
def f(sd):
    n=(4,5)[sd%2]; a=(Act*16)(); l=np.zeros((5,3),np.float32); o=W3(); v=VL.an1(co.c,C.byref(w0),n,C.c_double(SEC),C.c_ulonglong(sd),fl(300),fl(-630),fl(4330),a,0,l.ctypes.data_as(C.c_void_p),C.byref(o)); return v,[AT(x) for x in a[:n]],l.round().tolist(),o.step,o.c.blk+o.c.m
SEC=float(sys.argv[2]); S0=int(sys.argv[1])
if __name__=='__main__':
    with ProcessPoolExecutor(4) as ex: Q=sorted(ex.map(f,range(S0,S0+8)),key=lambda q:-q[0])
    for q in Q[:8]: print(round(q[0]),'end step',q[3],'m %.3f'%q[4],[(NMN[i],int(x[0]),int(x[1]),int(x[2])) for i,x in enumerate(q[2]) if x[0]]); 
    print(Q[0][1]); pickle.dump(Q,open('P1_%d.p'%S0,'wb'))
