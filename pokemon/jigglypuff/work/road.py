import sys; sys.path.insert(0,'/srv/sim/s')
from cart import *
co=course('cave'); E=co.road(4,lines=3,every=6)
S=np.array([-837.4,-813.7,-258.2])
d=np.linalg.norm(E[:,:3]-S,axis=1)
for cp in(0,.5,1):
    k=np.where(E[:,4]==cp)[0]
    print(cp,[(round(float(E[i,3]),3),E[i,:3].round().tolist(),int(d[i])) for i in k[::max(1,len(k)//22)]])
i=np.argsort(d)[:5]; print(E[i],d[i])
