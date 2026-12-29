from rsc import *
import time
PL=ct.CDLL('/tmp/r/libpano.so'); PL.pano.restype=ct.c_double
for i,k in enumerate(KEY): m=D[k].astype('f4').copy(); keep.append(m); PL.setm(i,m.ctypes.data_as(fp),len(m)); PL.mk(i,m.ctypes.data_as(fp),len(m))
PL.sett(T.ctypes.data_as(fp),len(T),TC.ctypes.data_as(ub)); PL.mk(-1,T.ctypes.data_as(fp),len(T))
IDX={k:i for i,k in enumerate(KEY)}
def mid(an,t):
    t=int(round(t)); 
    if an!=8: t=t//2*2
    while (an,float(t)) not in IDX: t-=1 if an==8 else 2
    return IDX[(an,float(t))]
def pano(E,M,jm=None):
    """M: list (x,y,z,yaw,an,t)"""
    n=len(M); d=np.array([m[:4] for m in M],'f8'); st=(ct.c_int*n)(*[mid(m[4],m[5]) for m in M]); o=np.zeros(16)
    if jm is None: jm=sum(1<<i for i,m in enumerate(M) if m[4]==8)
    E=np.array(E,'f8'); v=PL.pano(E.ctypes.data_as(dp),n,d.ctypes.data_as(dp),st,jm,o.ctypes.data_as(dp)); return v,o
if __name__=='__main__':
    for f in('c2d.p','c2e.p'):
        for r in sorted(pickle.load(open(f,'rb')),key=lambda r:-r[1])[:5]:
            q=r[2]; M=[(*pos(q,i),*KEY[int(q[8+4*i])]) for i in range(6)]; t=time.time(); v,o=pano(eye(q),M,1); print(round(r[1]),round(v),'yaw %.2f/%.2f pit %.2f/%.2f'%(q[3],o[1],q[4],o[2]),o[4:10],'%.1fms'%(1e3*(time.time()-t)))
PC=ct.CDLL('/tmp/r/libpanoc.so'); PC.panoc.restype=ct.c_double
for i,k in enumerate(KEY): m=D[k].astype('f4').copy(); keep.append(m); PC.setm(i,m.ctypes.data_as(fp),len(m)); PC.mk(i,m.ctypes.data_as(fp),len(m))
PC.sett(T.ctypes.data_as(fp),len(T),TC.ctypes.data_as(ub)); PC.mk(-1,T.ctypes.data_as(fp),len(T))
def panoc(E,M,jm=None):
    n=len(M); d=np.array([m[:4] for m in M],'f8'); st=(ct.c_int*n)(*[mid(m[4],m[5]) for m in M]); o=np.zeros(16)
    if jm is None: jm=sum(1<<i for i,m in enumerate(M) if m[4]==8)
    E=np.array(E,'f8'); return PC.panoc(E.ctypes.data_as(dp),n,d.ctypes.data_as(dp),st,jm,o.ctypes.data_as(dp))
