from B import *
import numpy as np
a,m,gap,ln=15,35,12,148; on=set(range(a,a+m))|set(range(a+m+gap,a+ln+gap)); v=int(sys.argv[1]); e=Biz('t21_%d'%v,secs=70); e.step()
for (n1,sx,k1,sy,k2,z) in [[(50,-127,18,127,28,100),(50,-127,18,127,31,100)],[(50,-127,20,127,30,100),(50,-127,16,127,33,100)],[(50,-100,24,100,36,100),(50,-100,22,100,40,100)],[(60,-127,18,127,34,110),(60,-127,18,127,36,110)]][v]:
    e.load('/srv/bz/w/R2.State'); o=[]
    for n in range(188):
        x=sx if n1<=n<n1+k1 else 0; y=sy if n1<=n<n1+k2 else 0; e.step(('R' if n in on else '')+(' Z' if n>=z else ''),x,y)
        if n in(z-1,z+12,z+20,187):
            c=cart(e); d=np.array(c['at'])-c['eye']; o.append((n,round(float(np.arctan2(d[0],d[2])),3),round(float(np.arctan2(d[1],np.hypot(d[0],d[2]))),3)))
    c=cart(e); s=stars(e); print((n1,sx,k1,sy,k2,z),o,'x',round(c['eye'][0]),c['T'],[(k[1],x['anim']//1632%2,round(x['at'],1)) for k,x in s.items() if k[0]==121])
e.close()
