import sys; sys.path.insert(0,'/srv/sim/s')
from lib import *; import time
L=[(37,a,float(t)) for a,(n,s) in {0:(40,8),2:(37,4),3:(15,5),4:(52,4),5:(10,5),6:(45,5),7:(54,6)}.items() for t in np.arange(0,n,s)]
t=time.time(); P=poses(L,'volcano'); print(len(L),time.time()-t)
for q,p in zip(L,P):
    m=p['mats'].reshape(-1,4,4)/65536.; v=p['verts']; h=np.c_[v[:,1:4],np.ones(len(v))]; w=np.einsum('ij,ijk->ik',h,m[v[:,0].astype(int)])[:,:3]; print(q,w.min(0).round(),w.max(0).round(),len(p['tris']))
