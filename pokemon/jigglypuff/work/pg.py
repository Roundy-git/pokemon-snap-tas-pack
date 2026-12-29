import sys; sys.path[:0]=['/srv/sim/s','/srv/bz/score']
from lib import *
import time
a,n=int(sys.argv[1]),int(sys.argv[2])
L=[(39,a,i*.5) for i in range(n)]; t=time.time(); 
for i in range(0,len(L),96): poses(L[i:i+96],'cave'); print(a,i,time.time()-t,flush=True)
