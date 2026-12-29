import ctypes as ct,pickle,numpy as np,math,sys
dp=ct.POINTER(ct.c_double); fp=ct.POINTER(ct.c_float); ub=ct.POINTER(ct.c_ubyte); keep=[]; D=pickle.load(open('/tmp/r/mk4_0.p','rb'))
O4=np.array([-7000.,0,1000.]); TR=D.pop('terrain'); KEY=sorted(D); T=(TR[0]+O4).astype('f4').copy(); TC=(np.array(TR[1])&0x400!=0).astype('u1').copy()
