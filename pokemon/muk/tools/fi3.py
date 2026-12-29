import sys,time
from fin import *
k=int(sys.argv[1]); t=time.time(); J=[(x,z,g2) for g2 in((829,1456),(808,1456)) for z in(2890,2920,2950,2980) for x in range(-430,-129,50)]
import random; random.seed(1); random.shuffle(J); out=[]
for x,z,g2 in J[k::3]:
    if time.time()-t>100: break
    y=math.atan2(-522-x,3790-z)+.05; v,j,q=h(([(868,-192,.75,5),(*g2,5.1,5),(x,z,y,0)],20,1.34,1.356,3)); print(g2[0],z,x,v,'p%.3f'%RK[int(q[0])],score(2,q)[2][:,3],flush=True)
