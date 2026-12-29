import r1; from f2 import *
import numpy as np
e=start('q2','V6_8_31_6'); e.go(); hold(e,3925); e.go('C_Up',2); e.go('',24); S=[]
def grab(): return np.frombuffer(e.rd(0x80380000,0x4000),'>f4').copy(), np.frombuffer(e.rd(0x80366000,0x1000),'>f4').copy()
S.append(grab())
for k in range(16): e.go('',2,60 if k>=10 else 0,80 if k<10 else 0); S.append(grab()); print(k,[round(v,3) for v in ang(cam(e))])
pickle.dump(S,open('q2.p','wb'))
for reg,base in ((0,0x80380000),(1,0x80366000)):
    A=np.array([s[reg] for s in S]); 
    with np.errstate(all='ignore'):
        d1=np.abs(np.diff(A[:8],axis=0))
        ok=np.isfinite(A).all(0)&(np.abs(A).max(0)<1e4)&(np.abs(A).max(0)>1e-3)&(d1.max(0)>1e-3)
    for i in np.where(ok)[0][:40]: print(hex(base+4*i),A[:,i].round(3).tolist())
e.close()
