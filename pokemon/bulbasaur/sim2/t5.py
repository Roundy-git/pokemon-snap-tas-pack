from sr import *
import ex
AL.useex(1); AL.ecb.restype=fl
for f in sorted(glob.glob('pool/*'))[:14]:
    n=f.split('_')[1]; r=pickle.load(open(f,'rb')); L,z=ex.plan(n,r); geo(z); t=time.time(); y,p=C.c_float.in_dll(AL,'AIMY').value,C.c_float.in_dll(AL,'AIMP').value; q=AL.ecb(C.byref(z),fl(y),fl(p)); t=time.time()-t; e=ex.exact(z); print(f,round(r[0]),'C',round(q),round(t*1000,1),'ms full',e[0])
