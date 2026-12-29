from sq2 import *; import time
C.seq2.restype=d_; C.seq2.argtypes=[dp,dp,ct.c_int]+[d_]*4+[dp]; C.qstest.restype=d_; C.qstest.argtypes=[dp,d_,d_]
s0,f=s0of('log_A4.p',1788); b=np.zeros(24); u=np.array([186.0, 1350.8, -3692.5, 68.0, 1672.9, -3895.6])
t=time.time(); 
for i in range(20): C.seq2(P_(s0),P_(u),2,1.195,.00008,.022,.06,P_(b))
print('seq',(time.time()-t)/20); t=time.time()
for i in range(100): C.qstest(P_(b),b[0],b[1])
print('qs',(time.time()-t)/100); C.setcfg(100,100,1,1,0,176)
import numpy as np
t=time.time(); s=fr(f)
for i in range(20): crowd(s,1500.,-3800.,600)
print('crowd600',(time.time()-t)/20)
