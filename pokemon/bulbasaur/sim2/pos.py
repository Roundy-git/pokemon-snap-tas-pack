import sys; sys.path[:0]=['/srv/sim/s']
from lib import *
import time; t=time.time()
a=sys.argv[1]
J=[(1,9,float(t)) for t in range(176)]+[(1,4,float(t)) for t in range(0,80,2)]+[(1,0,float(t)) for t in range(0,120,6)]
poses(J,3); print(len(J),time.time()-t)
