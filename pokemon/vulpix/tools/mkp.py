import sys; sys.path.insert(0,'/srv/sim/s')
from lib import *; import time
H=[(37,3,round(.5*k,1)) for k in range(1,30)]+[(37,7,float(k)) for k in range(0,54,3)]+[(37,4,float(t)) for t in range(3,52,3)]+[(37,6,float(t)) for t in range(0,45,3)]
for i in range(0,len(H),20):
    t=time.time()
    try: poses(H[i:i+20],'volcano')
    except Exception as e: print(e)
    print(i,time.time()-t,flush=True)
