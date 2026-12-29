from refine import *
from thr import _b
AN=ct.CDLL('/tmp/r/libann.so'); AN.init(_b,ct.c_uint32(0x802fba88)); AN.mkgrid(); assert AN.smsize()==cr.SZ
for f in('ann','evalx'): getattr(AN,f).restype=ct.c_double
for i,k in enumerate(KEY): m=D[k].astype('f4').copy(); keep.append(m); AN.setm(i,m.ctypes.data_as(fp),len(m)); AN.mk(i,m.ctypes.data_as(fp),len(m))
AN.sett(T.ctypes.data_as(fp),len(T),TC.ctypes.data_as(ub)); AN.mk(-1,T.ctypes.data_as(fp),len(T))
_m=np.zeros((10,101),'i2')
for a in(0,3,8,4,9):
    for t in range(101):
        try: _m[a,t]=mid(a,min(t,{0:59,3:31,8:100,4:29,9:54}[a]))
        except Exception as e: print('mid',a,t,e); break
AN.setmid(_m.ctypes.data_as(ct.c_void_p))
def eyes(tr,T0,n=1400):
    E=np.array([eye_p(tr(T0+i)) for i in range(n)]); AN.seteye(E.ctypes.data_as(dp),n,int(T0)); return E
def trange(tr,T0,a=4.70,b=4.88): 
    P=np.array([tr(T0+i) for i in range(1300)]); return int(T0+np.argmax(P>a)),int(T0+np.argmax(P>b))
def ann(s,plan,lo,tmin,tmax,secs,hot=60,seed=0,gap=45,y0=-.78,L0=None):
    AN.sety0(ct.c_double(y0),int(lo if L0 is None else L0))
    A=np.zeros((14,3)); A[:len(plan)]=[list(a[:3]) for a in plan]; k=ct.c_int(len(plan)); bt=ct.c_int(); lg=np.zeros(2)
    v=AN.ann(s.ctypes.data_as(ct.c_void_p),A.ctypes.data_as(dp),ct.byref(k),int(lo),int(tmin),int(tmax),gap,ct.c_double(secs),ct.c_double(hot),ct.c_uint64(seed+1),ct.byref(bt),ct.c_double(0),lg.ctypes.data_as(dp))
    return v,[tuple(a) for a in A[:k.value]],bt.value,int(lg[0]),int(lg[1])
def evalx(s,plan,tmin,tmax,gap=45):
    A=np.array([a[:3] for a in plan],'f8').reshape(-1,3).copy(); bt=ct.c_int(); return AN.evalx(s.ctypes.data_as(ct.c_void_p),A.ctypes.data_as(dp),len(A),tmin,tmax,gap,ct.byref(bt)),bt.value
