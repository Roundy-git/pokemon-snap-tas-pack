from z5 import *; import numpy as np
AL.gout.restype=fl; V,R=pickle.load(open('/tmp/z8.p','rb')); V=[wb(b) for b in V]
for vx,vy in [(.36,.27),(.352,.264),(.36,.26),(.37,.27),(.352,.27)]:
    fl.in_dll(AL,'VX').value=vx; fl.in_dll(AL,'VY').value=vy; t=time.time(); G=np.array([AL.gout(C.byref(z)) for z in V]); t=time.time()-t
    h=R>5700; print(vx,vy,round(1e6*t/len(V)),'us','all',round((G-R).mean()),round((G-R).std()),round(np.corrcoef(G,R)[0,1],3),'top',h.sum(),round((G-R)[h].mean()),round((G-R)[h].std()))
