import sys; sys.path[:0]=['/srv/sim/s','/srv/bz/score']
from lib import *; import time
t=time.time(); L=[(39,4,float(i)) for i in range(100)]
for i in range(0,100,8): poses(L[i:i+8],'cave'); print(i,time.time()-t,flush=True)
