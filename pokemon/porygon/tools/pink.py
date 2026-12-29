from gmap import *
import numpy as np, pickle
P=[(x,z) for x in range(2700,4760,8) for z in range(2800,4850,8) if (ground(x,z) or (0,0))[1]==0xff7fb2 and np.hypot(x-3737,z-3819)<1000]
P=np.array(P); print(len(P),P.min(0),P.max(0))
for c in('cp0','cp0.5','cp1'):
    r=pickle.load(open(c+'.p','rb'))
    for t in r:
        if 3.95<t[0]<4.02 or 4.95<t[0]<5.25: d=np.hypot(*(P-np.array([t[2][0],t[2][2]])).T); print(c,round(t[0],3),[round(v) for v in t[2]],'min d',round(d.min()),P[d.argmin()], ground(*P[d.argmin()]))
