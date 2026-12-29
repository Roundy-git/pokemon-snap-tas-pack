import sys; sys.path[:0]=['/srv/sim/s','/srv/star']
import numpy as np,time
from cart import *; from pth import T
co=course('valley'); 
R=[]
for b in (5,6):
    for e in co.road(b,lines=5,every=6): R.append((b,*e))
R0=R; print(len(R),R[0],R[-1])
OFF={5:np.array([14000,-6000,12000.]),6:np.array([16000,-7000,20000.])}
E=np.array([np.array(r[1:4])+OFF[r[0]] for r in R]); print(E[::60].round())
# keep only places where the path is near
K=3.0e8/1.  # placeholder
L=min(len(t) for t in T.values())
P=np.stack([T[k][:L]+[0,0,0] for k in(1,2,3)])   # 3,L,3
print('closest path point per eye', [ [int(np.linalg.norm(P[k]-e,axis=1).min()) for k in range(3)] for e in E[::60]])
np.save('/srv/star/E.npy',E); import pickle; pickle.dump(R,open('/srv/star/R.p','wb'))
