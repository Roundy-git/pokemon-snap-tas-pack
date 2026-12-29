from B import *
import numpy as np
a,m,gap,ln=15,35,12,148; on=set(range(a,a+m))|set(range(a+m+gap,a+ln+gap)); v=int(sys.argv[1]); e=Biz('t21_%d'%v,secs=70); e.step()
for (n1,sx,k1,sy,k2,z) in [[(50,-127,30,110,45,110),(50,-127,34,127,60,115)],[(60,-90,40,127,50,115),(80,-127,26,127,40,125)],[(50,-127,24,127,60,115),(50,-127,28,80,60,115)],[(90,-127,28,127,45,140),(100,-127,30,127,50,155)]][v]:
    e.load('/srv/bz/w/R2.State'); o=[]
    for n in range(188):
        x=sx if n1<=n<n1+k1 else 0; y=sy if n1<=n<n1+k2 else 0; e.step(('R' if n in on else '')+(' Z' if n>=z else ''),x,y)
        if n in(n1+10,n1+20,n1+30,n1+40,z-1,z,z+3,z+10,z+20,187):
            c=cart(e); d=np.array(c['at'])-c['eye']; o.append((n,round(float(np.arctan2(d[0],d[2])),3),round(float(np.arctan2(d[1],np.hypot(d[0],d[2]))),3),round(e.rf(0x80382C14),1),round(e.rf(0x80382C18),1)))
    c=cart(e); s=stars(e); print((n1,sx,k1,sy,k2,z),o,'x',round(c['eye'][0]),c['T'],[(k[1],x['anim']//1632%2,round(x['at'],1)) for k,x in s.items() if k[0]==121])
e.close()
