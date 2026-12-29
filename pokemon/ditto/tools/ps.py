import sys; sys.path.insert(0,'/srv/sim/s')
from lib import *
LEN={0:96,1:30,2:30,3:40,4:75,5:30,6:60,7:85,8:50}
L=[(132,a,float(t)) for a,n in LEN.items() for t in range(0,n,6 if a in(7,4,3) else 10)]
if __name__=='__main__':
    print(len(L)); P=poses(L,'cave')
    import numpy as np
    for q,p in zip(L,P):
        m=p['mats'].reshape(-1,4,4)/65536.; v=p['verts']; 
        X=np.array([[*r[1:4],1.]@m[r[0]] for r in v.astype(float)]); print(q[1:],'h %.0f w %.0f d %.0f'%(X[:,1].max(),np.ptp(X[:,0]),np.ptp(X[:,2])),end=' | ')
