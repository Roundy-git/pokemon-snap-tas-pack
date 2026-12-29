import sys; sys.path.insert(0,'/srv/sim/s')
from lib import *; import time
t=time.time(); r=grabs([record(2,0,(0,500,0),(0,400,-500),[dict(id=37,anim=3,time=q,pos=(0,300,-600)) for q in (.5,1.,1.5,.5)])]); s=r[0]; print(time.time()-t, s and [x for x in segs(s)][:12])
