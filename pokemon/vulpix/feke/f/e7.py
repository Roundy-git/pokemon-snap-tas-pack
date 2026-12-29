from sr import *
import numpy as np
w=ldw('w_M1.p'); w.nrand=0; Q=[]
for f in glob.glob('fin_M1_*.p')+glob.glob('sr_M1_*.p'):
    for o in pickle.load(open(f,'rb')):
        z=replay(w,o[1],o[2]); Q.append((o[0],z))
for mar in (22,30,40,60,200):
    C.c_float.in_dll(AL,'TMAR').value=mar; g=[AL.guess(C.byref(z),(C.c_float*12)()) for _,z in Q]; r=np.array([q[0] for q in Q]); g=np.array(g); print(mar,len(Q),'mean',round((g-r).mean()),'sd',round((g-r).std()),'corr',round(np.corrcoef(g,r)[0,1],3))
t=time.time(); 
for _ in range(100):
    for _,z in Q[:20]: AL.guess(C.byref(z),(C.c_float*12)())
print((time.time()-t)/2000*1e6,'us')
