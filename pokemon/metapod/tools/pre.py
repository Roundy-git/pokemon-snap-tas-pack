import sys,time
from cart import *; from lib import *
t0=time.time()
co=course('river'); E=co.road(3,lines=9,every=3); np.save('/srv/work/road3.npy',E)
cells=sorted({tuple(int(round(x/100)*100) for x in e[:3]) for e in E if e[3]>.35}); print(len(E),len(cells))
w=sys.argv[1]
if w=='p': poses([(11,a,float(t)) for a in (0,1,2) for t in range(1,40,2)],3); print('poses',time.time()-t0)
else:
    k=int(w); C_=cells[k::1] if k==0 else cells; terrains([(3,3,c) for c in C_]); print('ter',time.time()-t0)
