# same ride with zoom and stick during the dash: does anything change?
from B import *
import numpy as np
a,m,gap,ln=15,35,12,148; on=set(range(a,a+m))|set(range(a+m+gap,a+ln+gap)); v=int(sys.argv[1]); e=Biz('t20_%d'%v,secs=60); e.step(); e.load('/srv/bz/w/R2.State')
for n in range(188):
    b='R' if n in on else ''; st=(0,0)
    if v>=1 and n>=60: b=(b+' Z').strip()
    if v==2 and 70<=n<100: st=(-127,0)
    if v==3 and 70<=n<100: st=(0,127)
    e.step(b,*st)
    if n%10==0 or n>184 or (v>1 and 70<=n<80):
        c=cart(e); d=np.array(c['at'])-c['eye']; print(n,round(c['eye'][0],1),'yaw',round(float(np.arctan2(d[0],d[2])),3),'pit',round(float(np.arctan2(d[1],np.hypot(d[0],d[2]))),3),'fov' ,end=' | ')
s=stars(e); print('\nv',v,[(k[1],x['anim']//1632%2,round(x['at'],1)) for k,x in s.items() if k[0]==121]); e.close()
