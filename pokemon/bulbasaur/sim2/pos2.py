import sys; sys.path[:0]=['/srv/sim/s']
from lib import *
import time; t=time.time(); g=int(sys.argv[1])
LN={5:80,6:70,7:20,8:142,3:80,1:320,2:50}
J=[(1,a,float(t)) for a,s in ((5,2),(6,2),(8,4),(3,4),(7,4),(1,20),(2,6)) for t in range(0,LN[a],s)]
poses(J,3); print(len(J),time.time()-t)
