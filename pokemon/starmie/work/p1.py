import sys; sys.path.insert(0,'/srv/sim/s')
import time,numpy as np
from lib import *; from search import *
b=open('/srv/star/ref_photos.bin','rb').read(); p=b[3*0x3a0:4*0x3a0]
t=time.time(); M=mons_of(p); eye,at,l,bl,_=view_of(p)
M=sorted(M,key=lambda q:0 if q['id']==121 and q['anim']==1 else 1); M=[m for m in M if m['id']==121]
poses([(121,a,x) for a in(0,1) for x in np.arange(0,80,8.)],5)
print(time.time()-t)
s,m=compose(l,bl,M,eye); q=fast(s,eye,at,m); print(q.total,[ (n,getattr(q,n)) for n,_ in q._fields_ if n not in('img',)][:12])
print(best_aim(s,m,eye),angles(eye,at),time.time()-t)
