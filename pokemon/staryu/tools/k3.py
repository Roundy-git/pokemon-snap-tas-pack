from k1 import *
def az2(spot,f,mL,lat):
    c=newblk(3,1.0,1e-4); X.cstep(c,.000375,lat); x,z=10916,12307; acc=0.; on=0
    while c.blk+c.m<spot:
        acc+=f; r=acc>=1; acc-=r; X.cstep(c,.001125 if r else .000375,lat)
        e=rail(c.blk,c.m,lat); d=math.hypot(e[0]-x,e[2]-z)
        if c.blk+c.m>mL:
            if d<500: return None
            x+=19.8*(e[0]-x)/d; z+=19.8*(e[2]-z)/d
    return math.hypot(e[0]-x,e[2]-z),math.atan2(x-e[0],z-e[2])%6.2832
for sp in (4.9993,5.0814,5.1229,5.1605):
    for lat in (.1,.6): print(sp,lat,[ (f_,mL,[round(v,2) for v in q]) for f_ in (.3,.38,.5) for mL in (4.88,4.92,4.96) for q in [az2(sp,f_,mL,lat)] if q])
