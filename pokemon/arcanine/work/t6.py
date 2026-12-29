import sys; sys.path[:0]=['/srv/ga','/srv/arc']
from t1 import *
g=G('sv',60); g.load('ic3700')
for i in range(3701,4500):
    g.step(*L[i])
    if i in (3835,4035,4490): g.save('ic%d'%i); print(i,g.last,dsc(world(g)))
g.e.close()
