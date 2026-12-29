# points lost because apples on the ground stand in front of a Charmander
import math,numpy as np
def pen(E,M,ap,main=None):
    c=0
    for a in ap:
        if not a['on']: continue
        d=np.array(a['p'])-E; h=math.hypot(d[0],d[2]); b=math.atan2(d[0],d[2]); el=math.atan2(d[1],h); r=11/h; A=30*(340/h)**2; best=0
        for m in M:
            x,y,z=m[0]-E[0],m[1]-E[1],m[2]-E[2]; H=math.hypot(x,z)
            if H<=h+(16 if m[4]==8 else 11): # a nearer Charmander covers the apple
                if abs((math.atan2(x,z)-b+math.pi)%(2*math.pi)-math.pi)<24/H and math.atan2(y,H)<el<math.atan2(y+80,H): best=0 if H<=h else best; break
                continue
            w=26/H; o=max(0,min(1,(w+r-abs((math.atan2(x,z)-b+math.pi)%(2*math.pi)-math.pi))/(2*r))); v=max(0,min(1,(el+r-math.atan2(y,H))/(2*r)))*(el<math.atan2(y+85,H))
            best=max(best,A*o*v*2*(2 if m[4]==8 else 1))
        c+=best
    return c
