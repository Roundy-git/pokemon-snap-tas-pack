import ctypes as ct,pickle,numpy as np,math,json,sys
L=ct.CDLL('/tmp/m/libgms.so'); dp=ct.POINTER(ct.c_double); fp=ct.POINTER(ct.c_float); ub=ct.POINTER(ct.c_ubyte); ip=ct.POINTER(ct.c_int); keep=[]
D={}
for k in range(4): D.update(pickle.load(open('/tmp/m/gk1_%d.p'%k,'rb')))
TR=D.pop('terrain')
for a in range(5):
    for t in range(36): m=D[(a,float(t))].astype('f4').copy(); keep.append(m); L.setm(a*36+t,m.ctypes.data_as(fp),len(m))
T=TR[0].astype('f4').copy(); TC=(np.array(TR[1])&0x400!=0).astype('u1').copy(); L.sett(T.ctypes.data_as(fp),len(T),TC.ctypes.data_as(ub))
L.setk.argtypes=[ct.c_double]; L.sete.argtypes=[ct.c_double]*2; L.setk(.4); L.sete(0,0); L.setlim.argtypes=[ct.c_double]*2
g=np.load('/tmp/m/g10.npz'); r=np.load('/tmp/m/r10.npz')['M']; X0,Z0=g['xs'][0]-500.,g['zs'][0]-4000.; GY=[1000.,1000.,620.,730.]
L.setgrid.argtypes=[ct.c_int]*2+[ct.c_double]*3; L.setgrid(len(g['xs']),len(g['zs']),X0,Z0,10.); L.setreg.argtypes=[ct.c_int,fp,fp,ct.c_int,ct.c_double,ub]
def reg(i,m):
    iz,ix=np.nonzero(m); x=(X0+10*ix).astype('f4'); z=(Z0+10*iz).astype('f4'); u=m.astype('u1').copy(); keep.extend([x,z,u]); L.setreg(i,x.ctypes.data_as(fp),z.ctypes.data_as(fp),len(x),GY[i],u.ctypes.data_as(ub))
for i in range(4): reg(i,r[i])
RL=np.array(json.load(open('/tmp/m/rail.json'))); RL=RL[np.r_[True,np.diff(RL[:,0])>1e-4]]; RK=RL[:,0].copy(); RAIL=RL[:,1:].copy(); L.setrail.argtypes=[dp,ct.c_int]; L.setrail(RAIL.ctypes.data_as(dp),len(RAIL)); L.setlim(1e-6,40.)
L.score.restype=ct.c_double; L.score.argtypes=[ct.c_int,dp,ip,dp,dp]; L.anneal.restype=ct.c_double
L.anneal.argtypes=[ct.c_int,dp,ct.c_int,ct.c_double,ct.c_double,ct.c_int,ct.c_ulonglong,ct.c_int,dp]; L.eye.argtypes=[dp,dp]
def score(a,q,E=None): q=np.array(q,'f8'); w=(ct.c_int*20)(); x=(ct.c_double*1)(); e=None if E is None else np.array(E,'f8'); v=L.score(a,q.ctypes.data_as(dp),w,x,None if e is None else e.ctypes.data_as(dp)); return v,x[0],np.array(w).reshape(4,5)
def anneal(a,use=15,lo=None,hi=None,it=6000,seed=1,q0=None): 
    q=np.zeros(21) if q0 is None else np.array(q0,'f8'); x=(ct.c_double*1)(); v=L.anneal(a,q.ctypes.data_as(dp),use,lo,hi,it,seed,0 if q0 is None else 1,x); return v,x[0],q
def eye(q): q=np.array(q,'f8'); E=np.zeros(3); L.eye(q.ctypes.data_as(dp),E.ctypes.data_as(dp)); return E
def fidx(p): return float(np.searchsorted(RK,p))
if __name__=='__main__': print(len(RAIL),RK[0],RK[-1])
